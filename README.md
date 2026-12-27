# 🛒 AI-Powered Retail Sales & Customer Analytics Platform
        End-to-end data analytics capstone: **Python + SQL analysis, ML sales forecasting, RFM customer segmentation,
        churn-risk prediction, a natural-language insights feature, a cloud-hostable Streamlit live demo, and a Power BI-ready star schema.**

        🚀 **Live demo:** https://nikhil-ai-retail-sales-analytics.streamlit.app/

        ![Dashboard](images/dashboard_preview.png)
        ![Forecast](images/sales_forecast.png)

        ## Business problem
        Retail managers need to know: how much will we sell next quarter, who are our best customers, and who is about to stop buying — before revenue drops.

        ## Data (honest disclosure)
        Clearly-labelled **synthetic data generated with seed=42** (`data/retail_orders.csv`, 14,000 orders, 2,241 customers, Jan-2024–Dec-2025, 10 Indian cities). It is not real company data; patterns (festive seasonality, premium-customer spend) are built into the generator so methods can be demonstrated and reproduced.

        ## Results (computed from the data above)
        | KPI | Value |
        |---|---|
        | Total revenue | ₹52,868,399 |
        | Total profit | ₹11,776,204 |
        | Avg order value | ₹3,776 |
        | Return rate | 6.0% |
        | Top category / city | Electronics / Pune |
        | Forecast model (holdout last 6 months) | MAE ₹127,539, MAPE 4.8% |
        | Churn-risk model (Random Forest) | ROC-AUC 0.663, accuracy 63.7% |
        | Churn label rate (active Jul–Sep, dormant Oct–Dec 2025) | 33.8% |

        **Customer segments (RFM + K-Means, k=4):**
        | Segment | Customers |
        |---|---|
        | Occasional Shoppers | 633 |
| At-Risk / Dormant | 736 |
| Loyal Regulars | 432 |
| Champions | 440 |

        **Sales forecast 2026 H1 (linear trend + monthly seasonality):** total ₹15,244,389
        | Month | Forecast revenue |
        |---|---|
        | 2026-01 | ₹2,391,933 |
| 2026-02 | ₹2,401,899 |
| 2026-03 | ₹2,640,170 |
| 2026-04 | ₹2,536,680 |
| 2026-05 | ₹2,727,766 |
| 2026-06 | ₹2,545,943 |

        Top churn-risk drivers: spend, avg_order, recency_days, avg_discount.

        ## Architecture
        `data/` synthetic orders → Python cleaning/EDA + `sql/` queries → ML models (forecast, K-Means, Random Forest) →
        `app.py` Streamlit dashboard + NL question-answering (`src/insights.py`, rule/NLP-based, **no paid API key**) →
        `powerbi/` star-schema CSVs + DAX + dashboard preview.

        ## Run locally
        ```bash
        pip install -r requirements.txt
        streamlit run app.py
        python src/run_analysis.py
        ```
        ## Deploy free on Streamlit Community Cloud
        Push this repo to GitHub → share.streamlit.io → New app → select repo, branch `main`, file `app.py` → Deploy. No secrets/keys needed.

        ## Power BI
        See `powerbi/DATA_MODEL.md` + `powerbi/DAX_MEASURES.md`. The .pbix must be assembled in Power BI Desktop from the provided CSVs (not faked here).

        ## Tech stack
        Python, Pandas, NumPy, scikit-learn, SQL, Streamlit, Plotly, Power BI (DAX, star schema)
