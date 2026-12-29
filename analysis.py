import sys; sys.path.insert(0,".")
from common import *
d=pd.read_csv("funnel.csv"); st=["visitors","leads","qualified","customers"]
def rates(t):
    t=t.copy()
    t["visit_to_lead_%"]=t.leads/t.visitors*100; t["lead_to_qualified_%"]=t.qualified/t.leads*100
    t["qualified_to_customer_%"]=t.customers/t.qualified*100; t["visit_to_customer_%"]=t.customers/t.visitors*100
    return t
c=rates(d.groupby("channel")[st+["spend_rs","revenue_rs"]].sum()).sort_values("visit_to_customer_%",ascending=False)
tot=d[st].sum(); mo=rates(d.groupby("month")[st].sum())
paid=c[c.spend_rs>0].copy(); paid["cost_per_customer_rs"]=paid.spend_rs/paid.customers; paid["revenue_per_rs_spent"]=paid.revenue_rs/paid.spend_rs
paid=paid[["spend_rs","customers","cost_per_customer_rs","revenue_per_rs_spent"]].sort_values("cost_per_customer_rs")
fig,a=plt.subplots(2,2,figsize=(15,10))
fig.suptitle(f"Marketing Funnel 2025 (simulated data) | {tot.visitors:,} visitors → {tot.customers:,} customers ({tot.customers/tot.visitors:.2%})",fontweight="bold")
a[0,0].barh(st[::-1],tot[st[::-1]],color=BLUE); a[0,0].set_xscale("log"); a[0,0].set_title("Funnel volume (log scale)")
for i,s in enumerate(st[::-1]): a[0,0].text(tot[s],i,f" {tot[s]:,}",va="center")
a[0,0].set_xlim(right=tot.visitors*5)
a[0,1].barh(c.index[::-1],c["visit_to_customer_%"][::-1],color=BLUE); a[0,1].set_title("Visitor-to-customer conversion (%)")
a[1,0].bar(paid.index,paid.cost_per_customer_rs,color=BLUE); a[1,0].set_title("Cost per customer, paid channels (₹)")
a[1,1].plot(mo.index,mo["visit_to_customer_%"],marker="o",color=BLUE); a[1,1].set_ylim(0); a[1,1].tick_params(axis="x",rotation=45); a[1,1].set_title("Monthly conversion (%)")
plt.tight_layout(); plt.savefig("dashboard.png",dpi=130)
drop={"Visitor to lead":1-tot.leads/tot.visitors,"Lead to qualified":1-tot.qualified/tot.leads,"Qualified to customer":1-tot.customers/tot.qualified}
open("README.md","w").write(f"""# Marketing Funnel & Conversion Performance Analysis
Future Interns, Data Science & Analytics, Task 3

{NOTE}

![Dashboard](dashboard.png)

## Drop-off by stage
""" + "\n".join(f"- {k}: {v:.1%} lost" for k,v in drop.items()) + f"""

## Insights
- The largest drop is visitor to lead, so landing pages and lead capture are the first place to look.
- {c.index[0]} converts best ({c['visit_to_customer_%'].iloc[0]:.2f}%); {c.index[-1]} converts worst ({c['visit_to_customer_%'].iloc[-1]:.2f}%).
- {paid.index[-1]} has the highest cost per customer (₹{paid.cost_per_customer_rs.iloc[-1]:,.0f}) and returns ₹{paid.revenue_per_rs_spent.iloc[-1]:.2f} per rupee spent.
- {paid.index[0]} has the lowest cost per customer (₹{paid.cost_per_customer_rs.iloc[0]:,.0f}).

Revenue assumes ₹3,000 per customer. Spend excludes content, staff and tool costs, and channels with zero spend are not free in practice.

## Recommendations
1. A/B test landing pages and shorter lead forms.
2. Move part of the {paid.index[-1]} budget to cheaper channels in small steps, watching whether cost per customer holds.
3. Grow the referral programme and lead nurturing by email.
4. Add lead scoring so sales follows up the best leads first.

## Channel funnel
{table(c[st+['visit_to_lead_%','lead_to_qualified_%','qualified_to_customer_%','visit_to_customer_%']])}

## Paid channel economics
{table(paid)}

## Run
`python generate_data.py && python analysis.py` (needs pandas, numpy, matplotlib)
""")
