import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, pandas as pd
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False,"axes.titleweight":"bold"})
BLUE="#2563eb"
NOTE="**Data note:** this project uses simulated data (`generate_data.py`, fixed random seed). The patterns were built into the simulation, so the findings demonstrate the method and are not facts about a real business."
def table(df):
    rows=[[str(df.index.name or "")]+[str(c) for c in df.columns]]
    rows+=[[str(i)]+[f"{v:,.1f}" if isinstance(v,float) else f"{v:,}" for v in r] for i,r in zip(df.index,df.itertuples(index=False,name=None))]
    return "\n".join(["| "+" | ".join(rows[0])+" |","|"+"---|"*len(rows[0])]+["| "+" | ".join(r)+" |" for r in rows[1:]])
