# Power BI Data Model
Star schema: `fact_sales` (one row per order) joins to `dim_customer` on customer_id, `dim_date` on date_key.
Category/product are kept on the fact table for slicers; `dim_product` is provided for a snowflake option.
**.pbix note:** A genuine .pbix must be assembled in Power BI Desktop (Windows). Import the CSVs in this folder,
create the relationships above, paste measures from DAX_MEASURES.md, and recreate the dashboard shown in dashboard_preview.png.
No .pbix is faked in this repo.
