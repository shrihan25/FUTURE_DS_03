# Marketing Funnel & Conversion Performance Analysis
Future Interns, Data Science & Analytics, Task 3

**Data note:** this project uses simulated data (`generate_data.py`, fixed random seed). The patterns were built into the simulation, so the findings demonstrate the method and are not facts about a real business.

![Dashboard](dashboard.png)

## Drop-off by stage
- Visitor to lead: 93.7% lost
- Lead to qualified: 60.2% lost
- Qualified to customer: 82.8% lost

## Insights
- The largest drop is visitor to lead, so landing pages and lead capture are the first place to look.
- Referral converts best (1.87%); Social Ads converts worst (0.07%).
- Social Ads has the highest cost per customer (₹6,034) and returns ₹0.50 per rupee spent.
- Email has the lowest cost per customer (₹262).

Revenue assumes ₹3,000 per customer. Spend excludes content, staff and tool costs, and channels with zero spend are not free in practice.

## Recommendations
1. A/B test landing pages and shorter lead forms.
2. Move part of the Social Ads budget to cheaper channels in small steps, watching whether cost per customer holds.
3. Grow the referral programme and lead nurturing by email.
4. Add lead scoring so sales follows up the best leads first.

## Channel funnel
| channel | visitors | leads | qualified | customers | visit_to_lead_% | lead_to_qualified_% | qualified_to_customer_% | visit_to_customer_% |
|---|---|---|---|---|---|---|---|---|
| Referral | 65,624 | 8,436 | 4,682 | 1,226 | 12.9 | 55.5 | 26.2 | 1.9 |
| Email | 108,221 | 12,028 | 6,022 | 1,239 | 11.1 | 50.1 | 20.6 | 1.1 |
| Paid Search | 233,952 | 18,672 | 7,537 | 1,132 | 8.0 | 40.4 | 15.0 | 0.5 |
| Organic Search | 389,758 | 25,862 | 10,826 | 1,791 | 6.6 | 41.9 | 16.5 | 0.5 |
| Social Ads | 527,998 | 18,705 | 4,256 | 350 | 3.5 | 22.8 | 8.2 | 0.1 |

## Paid channel economics
| channel | spend_rs | customers | cost_per_customer_rs | revenue_per_rs_spent |
|---|---|---|---|---|
| Email | 324,663 | 1,239 | 262.0 | 11.4 |
| Referral | 393,744 | 1,226 | 321.2 | 9.3 |
| Paid Search | 2,105,568 | 1,132 | 1,860.0 | 1.6 |
| Social Ads | 2,111,992 | 350 | 6,034.3 | 0.5 |

## Run
`python generate_data.py && python analysis.py` (needs pandas, numpy, matplotlib)
