# Using the dynamic filters

[Workbook](../dashboard/Amazon_India_Management_Dashboard.xlsx) · [Dashboard](../README.md) · [Test results](VALIDATION_REPORT.md)

![Slicers worksheet with the eight controls](../screenshots/slicers.png)

## Choose a segment

Open **Slicers**. Choose **Apply filters** in B5. Each amber dropdown accepts a single value. All includes every value for that field. Different fields must all match.

| Cell | Field | Effect |
|---|---|---|
| B8 | Year | Limits dates to a calendar year |
| D8 | Month | Selects a month across the selected years |
| F8 | Category | Narrows the product list to five products in the category |
| H8 | Product | Selects a product from the current list |
| B11 | Order status | Limits results to a single recorded status |
| D11 | Payment method | Selects the checkout channel |
| F11 | Fulfillment | Selects the fulfillment method |
| H11 | Ship state | Selects the delivery destination |

**Set Product to All before changing Category.** A previous product can otherwise remain in the cell and cause zero matches. Leave Order status at All when measuring the overall return and cancellation rates.

## Compare and reset

1. Starting with every field at All, choose **2025** in B8. The four totals in row 17 update along with Dashboard and Insights. The dashboard’s selection cells link back to Slicers.
2. Switch B5 to **Show all orders**. The dashboard shows 10,000 orders while B8 retains 2025.
3. Switch B5 to **Apply filters**. You should see 3,744 orders again. Add UPI in D11 and Delivered in B11 to narrow the selection to 1,540 orders.
4. On **Insights**, use B7 to rank by Sales (₹ lakh), Profit (₹ lakh), Orders or Units. This selector changes the Insights ranking. Dashboard keeps its top ten by sales.
5. Reset all eight fields to **All**, B5 to **Apply filters** and the ranking to **Sales (₹ lakh)**. Confirm 10,000 orders and 19 passing checks.

## Desktop acceptance check

Open a working copy in Microsoft Excel, enable automatic calculation and repeat the steps above. Check that the chart labels are legible, the category dropdown narrows Product, the dashboard links return to Slicers and the four values match the [test cases](VALIDATION_REPORT.md). Close without saving to keep the release workbook unchanged.

The workbook uses data validation and formulas. No macros or native slicer objects are required. The time chart retains the entire date axis, so months outside the filter show zeros.
