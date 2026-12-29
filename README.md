# Amazon India Sales Dashboard

**Student** · Thota Sathwika  
**Tool used** · Microsoft Excel  
**Version** · 4.0.0
## Download Interactive Excel Dashboard

[📥 Download Excel Dashboard](https://github.com/ThotaSathwika/amazon-india-sales-dashboard/raw/refs/heads/main/dashboard/Amazon_India_Management_Dashboard.xlsx)

[📊 View Dashboard Preview](screenshots/dashboard.png)

[📄 View Dashboard PDF](screenshots/dashboard.pdf)

> GitHub may display a file preview limitation.
> Download the Excel workbook and open it in Microsoft Excel
> to explore interactive filters, charts, KPIs and insights.

[Excel dashboard](dashboard/Amazon_India_Management_Dashboard.xlsx) · [One-page PDF](screenshots/dashboard.pdf) · [Filter guide](docs/DYNAMIC_FILTER_GUIDE.md) · [Validation report](docs/VALIDATION_REPORT.md)

## 1. Project overview

This dashboard helps Ravi, the sales manager, decide which products to stock, where to investigate unsuccessful orders and which delivery channels need capacity. It connects sales and profit to individual orders so he can compare any selected segment with all 10,000 orders.

## 2. Dataset

The [course dataset](data/Amazon_Sales_Data_India.xlsx) contains 10,000 unique orders and 13 source fields from 1 January 2024 through 30 August 2026. It covers 25 products across five categories, four order statuses, five payment methods, three fulfillment methods and ten shipping states. The [field dictionary](data/README.md) describes the source and derived columns.

The dashboard answers four questions.

1. How did sales and profit change over time?
2. Which categories and products drive sales, profit and unit demand?
3. How many orders were delivered, shipped, returned or cancelled, and what order value was affected?
4. Which payment methods, fulfillment channels and states account for the most business?

## 3. Data preparation

- Preserved the original file and saved a [separate cleaned copy](data/cleaned_data.xlsx). Checks found no missing source values, duplicate rows or repeated order IDs.
- Standardized order dates and added Month, Year and Month-Year. Retained high-value orders so the distribution reflects the complete sample.
- Used the **AmazonData** table on **Cleaned_Data**. Its Included formula marks rows matching every active filter. The **Data_Cleaning** and **Checks** tabs document the work and reconcile totals.
- Kept all four order statuses. Returned and cancelled orders carry zero recorded profit. Their sales values remain in the headline total and appear separately in the order section.

## 4. KPI definitions

All figures below use the full dataset. With filters applied, the same formulas use only the matching rows.

| KPI | Formula | Full dataset |
|---|---|---:|
| Total sales | SUM of Total_Sales_INR for included orders | ₹155,789,893.89 |
| Total profit | SUM of Profit_INR for included orders | ₹33,167,008.49 |
| Total orders | Count of included rows with a unique Order_ID | 10,000 |
| Recorded units | SUM of included Quantity | 24,926 |
| Average order value | Total sales / total orders | ₹15,578.99 |
| Profit margin | Total profit / total sales | 21.29% |
| Delivered orders | Count included orders with Delivered status | 8,147 |
| Shipped orders | Count included orders with Shipped status | 868 |
| Returned orders | Count included orders with Returned status | 485 |
| Cancelled orders | Count included orders with Cancelled status | 500 |
| Return rate | Returned orders / total orders | 4.85% |
| Cancellation rate | Cancelled orders / total orders | 5.00% |
| Returned order value | SUM of recorded sales for Returned status | ₹7,960,583.45 |
| Cancelled order value | SUM of recorded sales for Cancelled status | ₹7,688,159.19 |
| Combined affected value | Returned order value + cancelled order value | ₹15,648,742.64 |

The dashboard uses ₹1 lakh for ₹100,000 and ₹1 crore for ₹10,000,000. The histogram groups orders in ₹10,000 intervals.

## 5. Dashboard preview

![Full dashboard with performance, products, order outcomes, channels and shipping states](screenshots/dashboard.png)

[Filter panel](screenshots/slicers.png) · [2025 comparison](screenshots/dashboard-2025.png) · [Product rankings and future actions](screenshots/insights.png) · [Chart interpretations](docs/CHART_GUIDE.md)

## 6. Key findings

1. **Performance improved over comparable dates.** Sales grew 8.10% from ₹3.83 crore to ₹4.14 crore and profit grew 10.22% from ₹80.14 lakh to ₹88.33 lakh. Both comparisons cover 1 January through 30 August in 2025 and 2026.
2. **Sales and volume tell different stories.** Electronics & Mobiles generated 79.32% of sales from 30.41% of units. Laptop Backpack, Power Bank 20000mAh and 5G Smartphone together contributed 49.05% of sales. Supply shortages in those products could materially affect revenue.
3. **Order exceptions differ by category.** Returns and cancellations affected 985 orders worth ₹1.56 crore. Electronics had 164 returns out of 3,045 orders (5.39%). Apparel had 148 cancellations out of 2,580 (5.74%). The two groups warrant different investigations.
4. **Checkout and fulfillment are concentrated.** UPI accounted for 4,972 orders and ₹7.85 crore in sales. Amazon (FBA) handled 7,054 orders and ₹10.75 crore. Interruptions to either channel could affect a large share of orders.
5. **Three destinations account for nearly half of demand.** Maharashtra, Karnataka and Delhi received 4,799 orders and contributed about 49% of sales. Maharashtra alone generated ₹63.02 lakh in profit.

## 7. Recommendations

1. Review weekly stock availability for the top three products. Pilot higher safety stock on one item and track stockouts, units sold and margin against an unchanged item.
2. Record reasons for Electronics returns and Apparel cancellations separately. Test clearer product specifications and delivery estimates, then compare the next month’s rates with 5.39% and 5.74%. Collect refunds before estimating financial losses.
3. Track UPI failures and FBA dispatch times in the three busiest states. Use the new data to test peak-period capacity changes and measure on-time delivery. Backtest a demand forecast against the same month last year before using it to plan purchases.

## 8. How to use the dashboard

1. Download the [workbook](dashboard/Amazon_India_Management_Dashboard.xlsx) and open it in Microsoft Excel with automatic calculation enabled.
2. Open **Slicers**, select **Apply filters** in B5 and choose **2025** in B8. With other choices at **All**, expect ₹5.74 crore sales, ₹1.22 crore profit, 3,744 orders and 9,372 units.
3. Choose **Show all orders** in B5 for a baseline comparison. Choose **Apply filters** to resume. Set Product to **All** before changing Category.
4. Review **Dashboard** for the 15 charts and **Insights** for the adjustable ranking. Change **Insights!B7** to compare products by sales, profit, orders or units. **Performance** provides detailed tables.
5. Restore all eight choices to **All** and B5 to **Apply filters**. See the [step-by-step guide](docs/DYNAMIC_FILTER_GUIDE.md).

## 9. Limitations

- The educational sample ends on 30 August 2026. A full-year comparison with 2026 would understate that year’s performance.
- Recorded sales include all statuses. The data lacks refund amounts, customer identifiers, stock levels and delivery timestamps, so it cannot establish realized losses, repeat purchases or delivery delays.
- Each formula-driven dropdown supports one value or All. The workbook uses no VBA or native slicer objects. The PNG and PDF previews are static renders. See [test coverage](docs/VALIDATION_REPORT.md) for the scope of verification.

---

[Publication instructions](docs/PUBLISH.md) · [Submission checklist](GITHUB_SUBMISSION_CHECKLIST.md) · [Changes](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Citation](CITATION.cff) · [MIT license](LICENSE) · [Dataset rights](NOTICE.md)
