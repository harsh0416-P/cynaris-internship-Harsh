"""Reproduce the PropValue analytical outputs using the provided synthetic data."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent
OUT=ROOT/"outputs"
OUT.mkdir(exist_ok=True)
t=pd.read_csv(ROOT/"data/p131_transactions.csv",parse_dates=["txn_date"])
m=pd.read_csv(ROOT/"p131_micro_markets.csv")
assert t.txn_id.is_unique and m.market_id.is_unique
assert not t.isna().any().any() and not m.isna().any().any()
assert t.market_id.isin(m.market_id).all()
assert (t.area_sqft>0).all() and (t.price_per_sqft>0).all()
assert (t.price_inr==t.price_per_sqft*t.area_sqft).all()
assert t.txn_date.notna().all()
assert t.latitude.between(-90,90).all() and t.longitude.between(-180,180).all()
t=t.merge(m[["market_id","micro_market","base_rate_sqft"]],on="market_id",validate="many_to_one")
t["month"]=t.txn_date.dt.to_period("M").dt.to_timestamp()
quality=pd.DataFrame({"column":t.columns,"dtype":t.dtypes.astype(str).values,"missing":t.isna().sum().values,"unique":t.nunique().values})
quality.to_csv(OUT/"data_profile.csv",index=False)
market=t.groupby("micro_market").agg(transactions=("txn_id","size"),median_price_sqft=("price_per_sqft","median"),mean_price_sqft=("price_per_sqft","mean"),median_price_inr=("price_inr","median"),mean_area_sqft=("area_sqft","mean"),base_rate_sqft=("base_rate_sqft","first")).reset_index()
market["share_pct"]=market.transactions/len(t)*100
market["historical_median_vs_base_pct"]=(market.median_price_sqft/market.base_rate_sqft-1)*100
market.to_csv(OUT/"market_comparison.csv",index=False)
monthly=t.groupby(["micro_market","month"],as_index=False).agg(median_price_sqft=("price_per_sqft","median"),transaction_count=("txn_id","size"))
monthly.to_csv(OUT/"monthly_metrics.csv",index=False)
cutoff=pd.Timestamp("2026-06-01")
forecast_rows=[]; metric_rows=[]
for name, g in monthly.groupby("micro_market"):
 g=g.sort_values("month").reset_index(drop=True)
 assert len(g)==36 and g.transaction_count.min()>0
 x=np.arange(len(g)).reshape(-1,1); y=g.median_price_sqft.to_numpy()
 train=(g.month<cutoff).to_numpy(); test=~train
 model=LinearRegression().fit(x[train],y[train]); pred=model.predict(x[test])
 naive=np.full(sum(test),y[train][-1])
 mape=lambda p:float(np.mean(np.abs((p-y[test])/y[test]))*100)
 metric_rows.append(dict(micro_market=name,train_months=int(sum(train)),test_months=int(sum(test)),mape_pct=mape(pred),naive_mape_pct=mape(naive),mae=float(mean_absolute_error(y[test],pred)),rmse=float(np.sqrt(mean_squared_error(y[test],pred)))))
 for dt,a,p,n in zip(g.month[test],y[test],pred,naive):forecast_rows.append(dict(micro_market=name,month=dt,actual=a,predicted=p,naive=n))
metrics=pd.DataFrame(metric_rows); metrics.to_csv(OUT/"trend_validation.csv",index=False)
forecast=pd.DataFrame(forecast_rows);forecast.to_csv(OUT/"trend_holdout_predictions.csv",index=False)
# Valuation estimates model rate rather than total, using only information available at query time.
market_names=sorted(t.micro_market.unique())
feature_names=["months_since_2023_12","bhk","area_sqft","floor","age_years","parking"]+["market_"+n for n in market_names]
def features(df):
 month=(df.txn_date.dt.year-2023)*12+df.txn_date.dt.month-12
 return np.column_stack([month,df.bhk,df.area_sqft,df.floor,df.age_years,df.parking]+[(df.micro_market==n).astype(int) for n in market_names])
train=t.txn_date<cutoff; test=~train
x=features(t)
y=t.price_per_sqft.to_numpy()
# Train using 30 historical months, evaluate six future months; estimate empirical residual interval.
model=LinearRegression().fit(x[train],y[train]); validation_pred=model.predict(x[test])
errors=y[test]-validation_pred
total_actual=t.loc[test,"price_inr"].to_numpy()
total_pred=validation_pred*t.loc[test,"area_sqft"].to_numpy()
v={"train_rows":int(train.sum()),"test_rows":int(test.sum()),"cutoff":str(cutoff.date()),"rate_mape_pct":float(np.mean(np.abs(errors/y[test]))*100),"rate_mae":float(mean_absolute_error(y[test],validation_pred)),"rate_rmse":float(np.sqrt(mean_squared_error(y[test],validation_pred))),"rate_r2":float(r2_score(y[test],validation_pred)),"price_mape_pct":float(np.mean(np.abs((total_actual-total_pred)/total_actual))*100),"price_mae_inr":float(mean_absolute_error(total_actual,total_pred))}
pd.DataFrame({"txn_id":t.loc[test,"txn_id"],"micro_market":t.loc[test,"micro_market"],"date":t.loc[test,"txn_date"],"actual_rate":y[test],"predicted_rate":validation_pred,"actual_price_inr":total_actual,"predicted_price_inr":total_pred}).to_csv(OUT/"valuation_holdout_predictions.csv",index=False)
final=LinearRegression().fit(x,y)
bounds={c:[float(t[c].min()),float(t[c].max())] for c in ["bhk","area_sqft","floor","age_years","parking"]}
model_doc={"feature_names":feature_names,"markets":market_names,"intercept":float(final.intercept_),"coefficients":final.coef_.tolist(),"low_residual":float(np.quantile(errors,.05)),"high_residual":float(np.quantile(errors,.95)),"min_date":str(t.txn_date.min().date()),"max_date":str(t.txn_date.max().date()),"feature_bounds":bounds,"validation":v}
(OUT/"valuation_model.json").write_text(json.dumps(model_doc,indent=2))
summary={"rows":len(t),"market_rows":len(m),"date_min":str(t.txn_date.min().date()),"date_max":str(t.txn_date.max().date()),"missing_values":0,"duplicate_ids":0,"unmatched_market_ids":0,"price_formula_mismatches":0,"total_price_inr":int(t.price_inr.sum()),"median_rate":float(t.price_per_sqft.median()),"median_price_inr":float(t.price_inr.median()),"trend_mape_pct":float(np.mean(np.abs((forecast.predicted-forecast.actual)/forecast.actual))*100),"valuation":v}
(OUT/"metrics.json").write_text(json.dumps(summary,indent=2))
# Chart 1
plt.style.use("seaborn-v0_8-whitegrid")
colors={"Baner":"#0b7285","Kharadi":"#e67700","Wakad":"#7950a0"}
fig,ax=plt.subplots(figsize=(9,4.2))
for n,g in monthly.groupby("micro_market"):
 ax.plot(g.month,g.median_price_sqft,label=n,color=colors[n],linewidth=2)
 a=forecast[forecast.micro_market==n];ax.plot(a.month,a.predicted,"--",color=colors[n],linewidth=2)
ax.axvline(cutoff,color="#555",ls=":",label="Holdout starts");ax.set(title="Monthly median rates and held-out trend predictions",ylabel="INR per sq ft",xlabel="Month");ax.legend(ncol=4,fontsize=8);fig.autofmt_xdate();fig.tight_layout();fig.savefig(OUT/"trend_validation.png",dpi=135);plt.close(fig)
fig,ax=plt.subplots(figsize=(8,3.6))
ax.bar(market.micro_market,market.median_price_sqft,color=[colors[n] for n in market.micro_market])
for i,row in market.iterrows():ax.text(i,row.median_price_sqft+160,f'{row.median_price_sqft:,.0f}',ha="center",weight="bold")
ax.set(ylim=(0,12500),ylabel="Median INR / sq ft",title="Price comparison across all three micro-markets");fig.tight_layout();fig.savefig(OUT/"market_comparison.png",dpi=135);plt.close(fig)
fig,ax=plt.subplots(figsize=(8,4))
for n,g in t.groupby("micro_market"):ax.scatter(g.longitude,g.latitude,s=7,alpha=.3,label=n,color=colors[n])
ax.legend();ax.set(xlabel="Longitude (degrees east)",ylabel="Latitude (degrees north)",title="Transaction locations (synthetic coordinates)");ax.set_aspect("equal",adjustable="box");fig.tight_layout();fig.savefig(OUT/"map_preview.png",dpi=135);plt.close(fig)
print(json.dumps(summary,indent=2)); print(metrics.to_string(index=False)); print(market.to_string(index=False))
