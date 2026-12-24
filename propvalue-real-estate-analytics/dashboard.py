"""Generate an offline, interactive coordinate-map dashboard."""
from pathlib import Path
import pandas as pd,json
ROOT=Path(__file__).resolve().parent
t=pd.read_csv(ROOT/"data/p131_transactions.csv")
m=pd.read_csv(ROOT/"p131_micro_markets.csv")
t=t.merge(m[["market_id","micro_market"]],on="market_id")
monthly=pd.read_csv(ROOT/"outputs/monthly_metrics.csv")
metrics=pd.read_csv(ROOT/"outputs/trend_validation.csv")
market=pd.read_csv(ROOT/"outputs/market_comparison.csv")
payload={"points":t[["micro_market","latitude","longitude","txn_date","price_per_sqft","price_inr","area_sqft"]].values.tolist(),"monthly":monthly.to_dict("records"),"markets":market.to_dict("records"),"trend":metrics.to_dict("records"),"centers":m.to_dict("records")}
template=Path(ROOT/"dashboard_template.html").read_text()
(ROOT/"outputs/dashboard.html").write_text(template.replace("__PAYLOAD__",json.dumps(payload,separators=(",",":"))),encoding="utf-8")
print("Dashboard generated:", ROOT/"outputs/dashboard.html")
