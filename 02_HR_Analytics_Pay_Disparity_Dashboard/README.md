# HR Analytics Dashboard — Pay & Experience Disparity

**Tools:** Power BI, DAX, Excel | **Timeframe:** Jul–Oct 2025
**Resume bullet:** *Cleaned and transformed HR datasets to build a multi-panel Power BI dashboard surfacing pay equity and experience disparity patterns, using DAX for role-level aggregations. Produced 3 evidence-based insights for compensation review and workforce planning.*

## Business context
An HR/People team wants to know: are we paying people fairly across roles,
departments, gender, and experience — and where is attrition risk
concentrated?

## What the project does
1. **Data**: 420 synthetic employee records across 7 departments and 20
   roles (`data/hr_employee_data.csv`) — gender, experience, tenure, CTC,
   performance rating, promotions, attrition risk.
2. **Excel workbook** (`HR_Pay_Experience_Dashboard.xlsx`) — a fully
   formula-driven (AVERAGEIFS/COUNTIFS, zero hardcoded values) dashboard
   with native charts, so you can open and demo it immediately without
   Power BI Desktop installed.
3. **Power BI build guide** (`powerbi_build_guide.md`) — exact DAX measures
   and page-by-page instructions to rebuild the same dashboard in Power BI
   Desktop in ~20 minutes, so you can also show a live .pbix in interviews.

## The 3 evidence-based insights this dashboard is built to surface
1. **Gender pay gap**: average CTC differs by gender even after accounting
   for role — worth a compensation-review flag, not just a training issue.
2. **Pay vs. experience curve**: CTC growth per year of experience differs
   by department, useful for identifying under-leveled senior staff.
3. **Attrition risk concentration**: "High" attrition risk clusters in
   specific departments/roles, not evenly spread — tells HR where retention
   effort should focus first.

## Files
- `generate_hr_data.py` — synthetic data generator
- `build_excel_dashboard.py` — builds the Excel version with formulas + charts
- `data/hr_employee_data.csv` — raw dataset
- `HR_Pay_Experience_Dashboard.xlsx` — the dashboard deliverable
- `powerbi_build_guide.md` — DAX + Power BI rebuild instructions

## How to re-run
```bash
python3 generate_hr_data.py
python3 build_excel_dashboard.py
```
