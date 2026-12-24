from fastapi.testclient import TestClient
from api import app
import json
from pathlib import Path
client=TestClient(app)
sample={"micro_market":"Baner","valuation_date":"2026-11-01","bhk":2,"area_sqft":1000,"floor":5,"age_years":8,"parking":1}
assert client.get("/health").status_code==200
records=[]
for name in ["Baner","Kharadi","Wakad"]:
    r=client.post("/valuation",json={**sample,"micro_market":name})
    assert r.status_code==200, r.text
    body=r.json(); assert body["estimated_value_inr"]>0
    assert body["empirical_90pct_value_range_inr"][0]<body["estimated_value_inr"]<body["empirical_90pct_value_range_inr"][1]
    records.append({"request":{**sample,"micro_market":name},"status":r.status_code,"response":body})
for bad in [{"area_sqft":0},{"micro_market":"Unknown"},{"valuation_date":"2027-01-01"},{"bhk":9}]:
    r=client.post("/valuation",json={**sample,**bad})
    assert r.status_code==422
    records.append({"invalid_request":bad,"status":r.status_code})
Path("outputs/api_test_results.json").write_text(json.dumps(records,indent=2))
print("8 checks passed: health, 3 market estimates, 4 invalid inputs; ranges checked.")
print(json.dumps(records[:3],indent=2))
