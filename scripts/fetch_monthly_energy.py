"""Build a separate monthly dataset from Energy-Charts and IMF/FRED.

The historical research snapshot is never overwritten. Output is written to
generated/ for review, with source definitions and differences from the snapshot.
"""
import argparse
import calendar
import datetime as dt
import json
from pathlib import Path
from urllib.request import urlopen

import numpy as np
import pandas as pd
import run_research

ROOT = Path(__file__).resolve().parent.parent
TZ = "Europe/Warsaw"
FRED = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=PNGASEUUSDM"
BASE = "https://api.energy-charts.info"

def checked_hourly(frame, start, end):
    frame = frame.sort_index()
    assert frame.index.is_unique and len(frame) >= 2, "Missing or duplicate timestamps"
    assert np.isfinite(frame.to_numpy(dtype=float)).all(), "Missing or nonfinite observations"
    step = frame.index[1] - frame.index[0]
    assert step in (pd.Timedelta(hours=1), pd.Timedelta(minutes=15)), step
    grid = pd.date_range(start, end, freq=step, inclusive="left").tz_convert("UTC")
    assert frame.index.equals(grid), "Incomplete delivery interval coverage"
    return frame.resample("h").mean()

def month_data(month):
    start = month.start_time.tz_localize(TZ)
    end = (month + 1).start_time.tz_localize(TZ)
    first = month.start_time.strftime("%Y-%m-%d")
    last = (month + 1).start_time - pd.Timedelta(days=1)
    dates = f"start={first}&end={last:%Y-%m-%d}"
    price_url = f"{BASE}/v2/price?bzn=PL&{dates}"
    # Complete years use the existing shared cache; recent months use direct requests.
    if month.year in (2024, 2025):
        with run_research.cached_urlopen(price_url) as response:
            prices = json.load(response)
    else:
        prices = run_research.request_json(price_url)
    assert prices["unit"].replace(" ", "") == "EUR/MWh"
    rows = prices["data"]
    spot = pd.Series([r["values"]["day_ahead_price"] for r in rows],
                     index=pd.to_datetime([r["timestamp"] for r in rows], utc=True),
                     dtype=float, name="price").to_frame()
    p = checked_hourly(spot, start, end)
    power = run_research.request_json(f"{BASE}/public_power?country=pl&{dates}")
    series = {r["name"]:r["data"] for r in power["production_types"]}
    required = {"wind_onshore_mw":"Wind onshore","solar_mw":"Solar","demand_mw":"Load"}
    assert set(required.values()).issubset(series), f"Missing categories: {set(required.values())-set(series)}"
    if "Wind offshore" in series:
        required["wind_offshore_mw"] = "Wind offshore"
    grid = pd.DataFrame({key:series[value] for key,value in required.items()},
                        index=pd.to_datetime(power["unix_seconds"],unit="s",utc=True),dtype=float)
    g = checked_hourly(grid,start,end)
    assert p.index.equals(g.index)
    # Sum MW x 1 hour and convert MWh to TWh.
    onshore = float(g.wind_onshore_mw.sum()/1e6)
    offshore = float(g.wind_offshore_mw.sum()/1e6) if "wind_offshore_mw" in g else np.nan
    return {"month":str(month), "price":float(p.price.mean()),
            "wind_onshore_twh":onshore,"wind_offshore_twh":offshore,
            "wind_twh":onshore+offshore if np.isfinite(offshore) else onshore,
            "wind_coverage":"onshore+offshore" if np.isfinite(offshore) else "onshore only; offshore series absent",
            "solar_twh":float(g.solar_mw.sum()/1e6),
            "demand_twh":float(g.demand_mw.sum()/1e6),"hours":len(g)}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--start",default="2024-01")
    parser.add_argument("--end",default="2025-12")
    args = parser.parse_args()
    first,last = pd.Period(args.start,"M"),pd.Period(args.end,"M")
    assert first <= last < pd.Period(pd.Timestamp.now(tz=TZ).date(),"M"), "Use completed months"
    gas = pd.read_csv(FRED)
    dates = gas.columns[0]
    gas["month"] = pd.to_datetime(gas[dates]).dt.to_period("M").astype(str)
    gas["gas_usd_mmbtu"] = pd.to_numeric(gas["PNGASEUUSDM"],errors="coerce")
    months = pd.period_range(first,last,freq="M")
    g = gas.set_index("month").gas_usd_mmbtu.reindex(months.astype(str))
    assert g.notna().all(), "Gas benchmark missing for requested month(s); do not impute"
    data = pd.DataFrame([month_data(month) for month in months])
    data["gas_usd_mmbtu"] = data.month.map(g)
    assert data.month.is_unique and len(data)==len(months)
    out = ROOT/"generated"
    out.mkdir(exist_ok=True)
    data.to_csv(out/"monthly_energy_api.csv",index=False)
    snapshot = pd.read_csv(ROOT/"data/monthly_energy_snapshot_2024_2025.csv")
    cols = ["price","wind_twh","solar_twh","demand_twh","gas_usd_mmbtu"]
    comparison = data.set_index("month")[cols].subtract(snapshot.set_index("month")[cols]).dropna(how="all")
    comparison.to_csv(out/"monthly_api_minus_snapshot.csv")
    (out/"monthly_api_sources.json").write_text(json.dumps({
        "retrieved_utc":dt.datetime.now(dt.timezone.utc).isoformat(),
        "price":"Energy-Charts PL day-ahead price, EUR/MWh; Bundesnetzagentur / SMARD.de",
        "power":"Energy-Charts public_power Poland; actual load and generation, integrated from MW to TWh",
        "wind":"See wind_coverage; missing offshore is not asserted to be zero",
        "gas":"IMF European natural gas benchmark via FRED PNGASEUUSDM, USD/MMBtu",
        "comparison":"Different sources and coverage; differences are not necessarily errors. The original regression snapshot is unchanged."
    },indent=2))
    print(f"Saved {len(data)} monthly observations; historical snapshot unchanged.")

if __name__ == "__main__":
    main()
