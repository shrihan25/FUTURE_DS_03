"""Simulated marketing funnel, Jan-Dec 2025: visitors > leads > qualified > customers."""
import numpy as np, pandas as pd
r=np.random.default_rng(11)
ch={"Organic Search":(30000,.065,.42,.17,0),"Paid Search":(18000,.080,.40,.15,9),"Social Ads":(40000,.035,.22,.08,4),
    "Email":(8000,.110,.50,.20,3),"Referral":(5000,.130,.55,.26,6)}
rows=[]
for m in pd.date_range("2025-01-01",periods=12,freq="MS"):
    for c,(v,a,b,s,cpv) in ch.items():
        vis=int(v*r.normal(1,.08)*(1+.015*m.month)); lead=r.binomial(vis,a*r.normal(1,.05)); q=r.binomial(lead,b); cu=r.binomial(q,s)
        rows.append((m.strftime("%Y-%m"),c,vis,lead,q,cu,vis*cpv,cu*3000))
pd.DataFrame(rows,columns=["month","channel","visitors","leads","qualified","customers","spend_rs","revenue_rs"]).to_csv("funnel.csv",index=False)
