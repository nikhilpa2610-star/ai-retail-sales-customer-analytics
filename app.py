import pandas as pd, plotly.express as px, streamlit as st
from src.insights import answer_question
st.set_page_config(page_title="AI Retail Analytics",layout="wide")
st.title("🛒 AI-Powered Retail Sales & Customer Analytics")
st.caption("Synthetic demo data (seed=42) • Python • SQL • ML forecast • RFM segmentation • Churn risk • Power BI-ready model")
df=pd.read_csv("data/retail_orders.csv",parse_dates=["order_date"])
c1,c2,c3,c4=st.columns(4)
c1.metric("Revenue",f"₹{df.revenue.sum()/1e7:.2f} Cr"); c2.metric("Orders",f"{len(df):,}")
c3.metric("Customers",f"{df.customer_id.nunique():,}"); c4.metric("Avg Order Value",f"₹{df.revenue.mean():,.0f}")
tab1,tab2,tab3,tab4=st.tabs(["📈 Sales & Forecast","👥 Segments","⚠️ Churn Risk","🤖 Ask AI (NL Insights)"])
with tab1:
    m=df.groupby(df.order_date.dt.to_period("M")).revenue.sum().reset_index(); m["order_date"]=m.order_date.dt.to_timestamp()
    st.plotly_chart(px.line(m,x="order_date",y="revenue",title="Monthly Revenue"),width="stretch")
    try:
        fc=pd.read_csv("data/sales_forecast_2026_h1.csv"); st.subheader("6-Month Sales Forecast (2026 H1)"); st.dataframe(fc,width="stretch")
    except FileNotFoundError: pass
    st.plotly_chart(px.bar(df.groupby("category").revenue.sum().reset_index(),x="category",y="revenue",title="Revenue by Category"),width="stretch")
with tab2:
    seg=pd.read_csv("data/customer_segments.csv"); st.dataframe(seg.segment.value_counts().rename_axis("segment").reset_index(name="customers"),width="stretch")
    st.plotly_chart(px.scatter(seg,x="frequency",y="monetary",color="segment",hover_data=["customer_id","recency"],title="RFM Segments (K-Means)"),width="stretch")
with tab3:
    risk=pd.read_csv("data/customer_churn_risk.csv").sort_values("churn_risk_score",ascending=False)
    st.write("Highest churn-risk customers (Random Forest, features from before Oct-2025, label = active Jul–Sep 2025, then no purchase Oct–Dec 2025):")
    st.dataframe(risk.head(25),width="stretch")
with tab4:
    q=st.text_input("Ask a question, e.g. 'Which city sells the most?' / 'churn risk?' / 'top category?'")
    if q:
        ans,table=answer_question(df,q); st.markdown(ans)
        if table is not None: st.dataframe(table)
