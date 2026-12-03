"""Rate-limited Energy-Charts reader and independent notebook runner for CI."""
import datetime as dt
import hashlib
import io
import json
import os
from pathlib import Path
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / ".energy-cache"
CACHE.mkdir(exist_ok=True)
STATE = CACHE / "last_request.json"
ORIGINAL = urllib.request.urlopen

def request_json(url):
    key = hashlib.sha256(url.encode()).hexdigest()
    path = CACHE / (key + ".json")
    if path.exists():
        return json.loads(path.read_text())
    endpoint = urllib.parse.urlsplit(url).path
    for attempt in range(5):
        state = json.loads(STATE.read_text()) if STATE.exists() else {}
        time.sleep(max(0, 35 - (time.time() - state.get(endpoint, 0))))
        state[endpoint] = time.time()
        STATE.write_text(json.dumps(state))
        try:
            print("Energy-Charts GET", url, flush=True)
            with ORIGINAL(url, timeout=90) as response:
                result = json.load(response)
            path.write_text(json.dumps(result))
            return result
        except urllib.error.HTTPError as exc:
            if exc.code != 429 and not 500 <= exc.code < 600:
                raise
            retry = exc.headers.get("Retry-After", "")
            try:
                wait = float(retry)
            except ValueError:
                from email.utils import parsedate_to_datetime
                try:
                    wait = (parsedate_to_datetime(retry) - dt.datetime.now(dt.timezone.utc)).total_seconds()
                except (TypeError, ValueError):
                    wait = 35 * (attempt + 1)
            print("HTTP", exc.code, "retry in", max(35, wait), "seconds", flush=True)
            if attempt == 4:
                raise
            time.sleep(max(35, wait))
        except (urllib.error.URLError, TimeoutError):
            if attempt == 4:
                raise
            time.sleep(35 * (attempt + 1))
    raise RuntimeError("Retry limit exhausted")

def cached_urlopen(url, *args, **kwargs):
    if not isinstance(url, str) or urllib.parse.urlsplit(url).hostname != "api.energy-charts.info":
        return ORIGINAL(url, *args, **kwargs)
    parsed = urllib.parse.urlsplit(url)
    q = urllib.parse.parse_qs(parsed.query)
    # Reuse complete annual price responses for date-only subsets within one year.
    if parsed.path == "/v2/price" and q.get("bzn") == ["PL"]:
        start, end = q["start"][0], q["end"][0]
        if len(start) == len(end) == 10 and start[:4] == end[:4]:
            year = start[:4]
            annual = f"https://api.energy-charts.info/v2/price?bzn=PL&start={year}-01-01&end={year}-12-31"
            payload = request_json(annual)
            if url != annual:
                from zoneinfo import ZoneInfo
                tz = ZoneInfo("Europe/Warsaw")
                rows = [r for r in payload["data"] if start <= dt.datetime.fromisoformat(r["timestamp"]).astimezone(tz).date().isoformat() <= end]
                if not rows:
                    raise ValueError("Empty price subset")
                payload = dict(payload, data=rows)
                if len(rows)>1:
                    step = dt.datetime.fromisoformat(rows[1]["timestamp"]).timestamp() - dt.datetime.fromisoformat(rows[0]["timestamp"]).timestamp()
                    payload["interval_minutes"] = int(step / 60)
            return io.BytesIO(json.dumps(payload).encode())
    return io.BytesIO(json.dumps(request_json(url)).encode())

def install():
    urllib.request.urlopen = cached_urlopen

def main():
    import nbformat
    from nbclient import NotebookClient
    os.chdir(ROOT)
    out = ROOT / "generated"
    out.mkdir(exist_ok=True)
    notebooks = ["00_annual_overview_methods.ipynb", "03_business_methods.ipynb",
                 "01_monthly_price_methods.ipynb", "02_weekday_weekend_methods.ipynb"]
    report = {}
    for name in notebooks:
        nb = nbformat.read(ROOT / "methods" / name, as_version=4)
        nb.cells.insert(0, nbformat.v4.new_code_cell(
            "import sys; sys.path.insert(0, 'scripts')\nimport run_research; run_research.install()\n%matplotlib inline"))
        # Preserve the original files and write fresh executed copies separately.
        try:
            NotebookClient(nb, timeout=1800, kernel_name="python3",
                           resources={"metadata": {"path": str(ROOT)}}).execute()
            report[name] = {"status": "success"}
        except Exception as exc:
            report[name] = {"status": "failed", "error": str(exc)[-4000:]}
            print(name, "FAILED", str(exc)[-1500:], flush=True)
        finally:
            nbformat.write(nb, out / name)
            (out / "execution_status.json").write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2), flush=True)
    if any(r["status"] != "success" for r in report.values()):
        raise SystemExit(1)

if __name__ == "__main__":
    main()
