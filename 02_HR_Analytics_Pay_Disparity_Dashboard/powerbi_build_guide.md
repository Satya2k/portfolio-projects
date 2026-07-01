# Power BI Build Guide — Pay & Experience Disparity Dashboard

This project was originally built and delivered in **Power BI Desktop**. Since
Power BI files (.pbix) can't be generated outside the Power BI application
itself, this guide lets you rebuild the exact same dashboard in Power BI in
under 20 minutes, using the data in `data/hr_employee_data.csv`. The Excel
version (`HR_Pay_Experience_Dashboard.xlsx`) is a faithful stand-in you can
show immediately, but doing this Power BI build once means you can speak to
it fluently and show a live .pbix in interviews.

## Step 1 — Load the data
1. Open Power BI Desktop → **Get Data** → **Text/CSV** → select `hr_employee_data.csv`.
2. Click **Transform Data** to open Power Query. Confirm data types:
   `Experience_Years`, `Tenure_Years`, `Annual_CTC_Lakhs` → Decimal Number;
   `Performance_Rating`, `Promotions_Count` → Whole Number; rest → Text.
3. Click **Close & Apply**.

## Step 2 — Create DAX measures
Go to **Modeling → New Measure** and add each of the following to the table
(e.g. `hr_employee_data`):

```DAX
Avg CTC (Lakhs) = AVERAGE(hr_employee_data[Annual_CTC_Lakhs])

Headcount = COUNTROWS(hr_employee_data)

Avg Experience (Yrs) = AVERAGE(hr_employee_data[Experience_Years])

Avg CTC - Male =
CALCULATE([Avg CTC (Lakhs)], hr_employee_data[Gender] = "Male")

Avg CTC - Female =
CALCULATE([Avg CTC (Lakhs)], hr_employee_data[Gender] = "Female")

Gender Pay Gap % =
DIVIDE([Avg CTC - Male] - [Avg CTC - Female], [Avg CTC - Male])

CTC per Year of Experience =
DIVIDE([Avg CTC (Lakhs)], [Avg Experience (Yrs)])

High Attrition Risk Count =
CALCULATE([Headcount], hr_employee_data[Attrition_Risk] = "High")

High Attrition Risk % =
DIVIDE([High Attrition Risk Count], [Headcount])

Avg Performance Rating = AVERAGE(hr_employee_data[Performance_Rating])
```

## Step 3 — Build the report pages
**Page 1 — Pay Equity Overview**
- Card visuals: `Avg CTC (Lakhs)`, `Gender Pay Gap %`, `Headcount`
- Clustered column chart: Axis = `Role`, Legend = `Gender`, Values = `Avg CTC (Lakhs)`
- Line/scatter chart: Axis = `Experience_Years`, Values = `Annual_CTC_Lakhs`,
  Legend = `Gender` (shows the pay-vs-experience curve diverging by gender)

**Page 2 — Department & Attrition View**
- Column chart: Axis = `Department`, Values = `Headcount` and `Avg CTC (Lakhs)`
  (use a combo chart with a secondary axis for CTC)
- Donut chart: Legend = `Attrition_Risk`, Values = `Headcount`
- Matrix table: Rows = `Department`, Columns = `Attrition_Risk`, Values = `Headcount`

**Page 3 — Filters / Slicers**
- Add slicers for `Department`, `Location`, `Gender`, `Attrition_Risk` and
  sync them across both pages (Format → Edit Interactions / Sync Slicers).

## Step 4 — Formatting
- Apply a consistent theme (View → Themes) — a navy/teal corporate palette
  works well for HR dashboards.
- Add data labels to bar/column charts.
- Add a tooltip page or basic tooltips showing `Avg CTC`, `Headcount`, and
  `Avg Experience` when hovering a Role or Department.

## Talking points if asked "why Power BI and not just Excel"
- DAX measures recalculate dynamically as slicers/filters change — no manual
  pivot refresh needed.
- Row-level security and easier scheduled refresh if this were connected to
  a live HRMS instead of a CSV export.
- Cross-filtering between visuals (click a department, see gap update
  everywhere) is native to Power BI, not natively possible with static Excel
  pivot charts without VBA.
