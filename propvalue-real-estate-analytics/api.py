"""Local prototype valuation API (FastAPI). Use training data only, not real investment advice."""
from pathlib import Path
from datetime import date
import json
from typing import Literal
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
MODEL=json.loads((Path(__file__).parent/"outputs/valuation_model.json").read_text())
app=FastAPI(title="PropValue | Synthetic Valuation API",version="1.0.0")
class ValuationRequest(BaseModel):
    micro_market: Literal["Baner","Kharadi","Wakad"]
    valuation_date: date
    bhk: int=Field(ge=1,le=3)
    area_sqft: int=Field(ge=381,le=1709)
    floor: int=Field(ge=0,le=22)
    age_years: int=Field(ge=0,le=20)
    parking: Literal[0,1]
@app.get("/health")
def health():return {"status":"ok","markets":MODEL["markets"],"synthetic":True}
@app.post("/valuation")
def valuation(q:ValuationRequest):
    if not date.fromisoformat(MODEL["min_date"])<=q.valuation_date<=date.fromisoformat(MODEL["max_date"]):
        raise HTTPException(422,"Date outside observed training period.")
    month=(q.valuation_date.year-2023)*12+q.valuation_date.month-12
    x=[month,q.bhk,q.area_sqft,q.floor,q.age_years,q.parking]+[int(q.micro_market==n) for n in MODEL["markets"]]
    estimate=MODEL["intercept"]+sum(a*b for a,b in zip(x,MODEL["coefficients"]))
    return {"micro_market":q.micro_market,"estimated_rate_inr_sqft":round(estimate,2),"estimated_value_inr":round(estimate*q.area_sqft),"empirical_90pct_value_range_inr":[round(max(0,estimate+MODEL["low_residual"])*q.area_sqft),round(max(0,estimate+MODEL["high_residual"])*q.area_sqft)],"disclaimer":"Synthetic-data estimate; empirical holdout residual range, not an appraisal or guarantee."}
