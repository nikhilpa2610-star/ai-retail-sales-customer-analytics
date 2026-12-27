"""Rule/NLP-based natural-language question -> insight engine (no external LLM/API key)."""
import re, pandas as pd
def answer_question(df, q):
    q=q.lower(); d=df.copy(); d["order_date"]=pd.to_datetime(d["order_date"])
    def top(col,metric="revenue"):
        g=d.groupby(col)[metric].sum().sort_values(ascending=False)
        return g.index[0], g.iloc[0], g
    if any(x in q for x in ["forecast","predict","next","future"]):
        m=d.groupby(d.order_date.dt.to_period("M")).revenue.sum()
        return f"Average monthly revenue is ₹{m.mean():,.0f}. See the Forecast tab / data/sales_forecast_2026_h1.csv for the 6-month model forecast.", None
    if "churn" in q or "risk" in q or "inactive" in q:
        last=d.groupby("customer_id").order_date.max(); inactive=(d.order_date.max()-last).dt.days
        return f"{(inactive>180).sum()} customers have not ordered in 180+ days — these are the first retention targets. See customer_churn_risk.csv for model scores.", inactive.describe()
    if "segment" in q or "loyal" in q or "champion" in q:
        return "Customers are segmented with RFM + K-Means into Champions, Loyal Regulars, Occasional Shoppers and At-Risk/Dormant. See data/customer_segments.csv.", None
    for col,words in [("category",["category","product"]),("city",["city"]),("region",["region"]),("channel",["channel","online","store","app"]),("payment_method",["payment","upi","card"])]:
        if any(x in q for x in words):
            name,val,g=top(col); return f"Top {col} by revenue is **{name}** with ₹{val:,.0f} ({val/d.revenue.sum()*100:.1f}% of total revenue).", g
    if "return" in q: return f"Return rate is {d.returned.mean()*100:.1f}% of orders.", d.groupby("category").returned.mean().sort_values(ascending=False)*100
    if "profit" in q: 
        name,val,g=top("category","profit"); return f"Total profit is ₹{d.profit.sum():,.0f}. Most profitable category: **{name}** (₹{val:,.0f}).", g
    if "average" in q or "aov" in q: return f"Average order value is ₹{d.revenue.mean():,.0f} across {len(d):,} orders.", None
    return f"Total revenue is ₹{d.revenue.sum():,.0f} from {len(d):,} orders and {d.customer_id.nunique():,} customers. Try asking: 'top category?', 'which city sells most?', 'churn risk?', 'forecast?'", None
