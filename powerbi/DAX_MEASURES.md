# DAX Measures (paste into Power BI Desktop)
```DAX
Total Revenue = SUM(fact_sales[revenue])
Total Profit = SUM(fact_sales[profit])
Total Orders = COUNTROWS(fact_sales)
Total Customers = DISTINCTCOUNT(fact_sales[customer_id])
Avg Order Value = DIVIDE([Total Revenue],[Total Orders])
Profit Margin % = DIVIDE([Total Profit],[Total Revenue])
Return Rate % = DIVIDE(SUM(fact_sales[returned]),[Total Orders])
Revenue MoM % = VAR cur=[Total Revenue] VAR prev=CALCULATE([Total Revenue],DATEADD(dim_date[date],-1,MONTH)) RETURN DIVIDE(cur-prev,prev)
Revenue YTD = TOTALYTD([Total Revenue],dim_date[date])
```
