# Data provenance and dictionary

| File | Purpose |
|---|---|
| [Amazon_Sales_Data_India.xlsx](Amazon_Sales_Data_India.xlsx) | Original educational dataset supplied for the Amazon India Dashboard assignment, byte-for-byte unchanged |
| [cleaned_data.xlsx](cleaned_data.xlsx) | Separate cleaned copy with typed dates and derived time attributes |

**Original data SHA-256:** `3a96bee1154336d797fbb78df4737a047c1827b1a13fb71798e71df63255a0f9`

**Coverage:** 10,000 unique orders across 13 source fields from 1 January 2024–30 August 2026. The course supplied these educational records.

## Source fields

| Field | Meaning |
|---|---|
| Order_ID | Unique order identifier |
| Order_Date | Recorded order date |
| Category | Product category |
| Product | Product name |
| Quantity | Number of units recorded in the order |
| Unit_Price_INR | Unit price in Indian rupees |
| Discount_Pct | Discount fraction, displayed as a percentage |
| Total_Sales_INR | Recorded order sales value in Indian rupees |
| Profit_INR | Recorded order profit in Indian rupees |
| Payment_Method | Payment channel |
| Fulfillment | Fulfillment method |
| Order_Status | Delivered, Shipped, Returned or Cancelled |
| Ship_State | Recorded destination state |

## Derived fields

- **Month** holds the calendar month abbreviation.
- **Year** holds the calendar year.
- **Month-Year** stores a sortable YYYY-MM key.
- **Included** exists only in the workbook’s working table. With Apply filters selected in Slicers!B5, a row has value 1 if it matches every active choice. Show all orders includes every row while preserving the choices.

Cancelled and returned orders remain in the working dataset, and their recorded order values are presented separately. Actual refunds and realized losses cannot be determined from the source.

## Data rights

The source and derived data are excluded from the project's MIT license. Verify redistribution permission before making the repository public. See [NOTICE](../NOTICE.md).
