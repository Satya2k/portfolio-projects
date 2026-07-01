"""Build the HR Analytics Excel workbook: raw data + formula-driven summary
tables (AVERAGEIFS/COUNTIFS, not hardcoded) + native Excel charts, mirroring
what will be rebuilt as a Power BI dashboard (see powerbi_build_guide.md)."""
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.utils import get_column_letter

df = pd.read_csv("/home/claude/proj2/data/hr_employee_data.csv")

HEADER_FILL = PatternFill("solid", start_color="1F4E78", end_color="1F4E78")
HEADER_FONT = Font(bold=True, color="FFFFFF", name="Arial", size=10)
TITLE_FONT = Font(bold=True, size=14, name="Arial", color="1F4E78")
LABEL_FONT = Font(bold=True, name="Arial", size=10)
THIN = Side(style="thin", color="D9D9D9")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

wb = Workbook()

# ---------------- Raw_Data sheet ----------------
ws = wb.active
ws.title = "Raw_Data"
for j, col in enumerate(df.columns, 1):
    c = ws.cell(row=1, column=j, value=col)
    c.font = HEADER_FONT; c.fill = HEADER_FILL; c.alignment = Alignment(horizontal="center")
for i, row in enumerate(df.itertuples(index=False), 2):
    for j, val in enumerate(row, 1):
        ws.cell(row=i, column=j, value=val)
for j, col in enumerate(df.columns, 1):
    ws.column_dimensions[get_column_letter(j)].width = max(14, len(col) + 2)
ws.freeze_panes = "A2"
last_row = len(df) + 1

# ---------------- Dashboard sheet ----------------
dash = wb.create_sheet("Dashboard")
dash.sheet_view.showGridLines = False
dash["B2"] = "Pay & Experience Disparity Dashboard"
dash["B2"].font = TITLE_FONT
dash["B3"] = "Voolapalli / Sample HR Dataset — 420 employees across 7 departments"
dash["B3"].font = Font(italic=True, size=10, color="666666")

roles = sorted(df["Role"].unique())
genders = ["Male", "Female", "Non-Binary"]

# Table 1: Avg CTC by Role x Gender (formula driven)
start_row = 6
dash.cell(row=start_row, column=2, value="Avg Annual CTC (Lakhs) by Role & Gender").font = LABEL_FONT
hdr_row = start_row + 1
dash.cell(row=hdr_row, column=2, value="Role").font = HEADER_FONT
dash.cell(row=hdr_row, column=2).fill = HEADER_FILL
for gi, g in enumerate(genders, 3):
    cell = dash.cell(row=hdr_row, column=gi, value=g)
    cell.font = HEADER_FONT; cell.fill = HEADER_FILL
for ri, role in enumerate(roles, hdr_row + 1):
    dash.cell(row=ri, column=2, value=role)
    for gi, g in enumerate(genders, 3):
        col_letter = get_column_letter(gi)
        formula = (f'=IFERROR(AVERAGEIFS(Raw_Data!$H$2:$H${last_row},'
                   f'Raw_Data!$C$2:$C${last_row},$B{ri},'
                   f'Raw_Data!$D$2:$D${last_row},{col_letter}${hdr_row}),"")')
        dash.cell(row=ri, column=gi, value=formula).number_format = "0.00"
role_table_end = hdr_row + len(roles)

# Table 2: Headcount & Avg CTC by Department (formula driven)
depts = sorted(df["Department"].unique())
start2 = role_table_end + 3
dash.cell(row=start2, column=2, value="Headcount & Avg CTC by Department").font = LABEL_FONT
hdr2 = start2 + 1
for j, label in enumerate(["Department", "Headcount", "Avg CTC (Lakhs)", "Avg Experience (Yrs)"], 2):
    c = dash.cell(row=hdr2, column=j, value=label); c.font = HEADER_FONT; c.fill = HEADER_FILL
for ri, dep in enumerate(depts, hdr2 + 1):
    dash.cell(row=ri, column=2, value=dep)
    dash.cell(row=ri, column=3, value=f'=COUNTIF(Raw_Data!$B$2:$B${last_row},$B{ri})')
    dash.cell(row=ri, column=4, value=(f'=ROUND(AVERAGEIF(Raw_Data!$B$2:$B${last_row},$B{ri},'
                                        f'Raw_Data!$H$2:$H${last_row}),2)'))
    dash.cell(row=ri, column=5, value=(f'=ROUND(AVERAGEIF(Raw_Data!$B$2:$B${last_row},$B{ri},'
                                        f'Raw_Data!$F$2:$F${last_row}),2)'))
dept_table_end = hdr2 + len(depts)

# Table 3: Attrition risk distribution
start3 = dept_table_end + 3
dash.cell(row=start3, column=2, value="Attrition Risk Distribution").font = LABEL_FONT
hdr3 = start3 + 1
dash.cell(row=hdr3, column=2, value="Risk Level").font = HEADER_FONT
dash.cell(row=hdr3, column=2).fill = HEADER_FILL
dash.cell(row=hdr3, column=3, value="Headcount").font = HEADER_FONT
dash.cell(row=hdr3, column=3).fill = HEADER_FILL
for ri, level in enumerate(["Low", "Medium", "High"], hdr3 + 1):
    dash.cell(row=ri, column=2, value=level)
    dash.cell(row=ri, column=3, value=f'=COUNTIF(Raw_Data!$J$2:$J${last_row},$B{ri})')
risk_table_end = hdr3 + 3

for r in list(range(hdr_row, role_table_end + 1)) + list(range(hdr2, dept_table_end + 1)) + list(range(hdr3, risk_table_end + 1)):
    for c in range(2, 6):
        dash.cell(row=r, column=c).border = BORDER

dash.column_dimensions["A"].width = 3
dash.column_dimensions["B"].width = 26
for col in "CDE":
    dash.column_dimensions[col].width = 16

# ---------------- Charts ----------------
# Chart 1: CTC by Role & Gender (clustered bar)
chart1 = BarChart(); chart1.type = "col"; chart1.title = "Avg Annual CTC by Role & Gender (Lakhs)"
chart1.y_axis.title = "Avg CTC (Lakhs)"; chart1.height = 9; chart1.width = 20
data = Reference(dash, min_col=3, max_col=5, min_row=hdr_row, max_row=role_table_end)
cats = Reference(dash, min_col=2, min_row=hdr_row + 1, max_row=role_table_end)
chart1.add_data(data, titles_from_data=True); chart1.set_categories(cats)
dash.add_chart(chart1, "G6")

# Chart 2: Headcount by department (bar) + line for avg CTC
chart2 = BarChart(); chart2.type = "col"; chart2.title = "Headcount by Department"
chart2.height = 9; chart2.width = 20
data2 = Reference(dash, min_col=3, min_row=hdr2, max_row=dept_table_end)
cats2 = Reference(dash, min_col=2, min_row=hdr2 + 1, max_row=dept_table_end)
chart2.add_data(data2, titles_from_data=True); chart2.set_categories(cats2)
dash.add_chart(chart2, "G26")

chart3 = LineChart(); chart3.title = "Avg CTC by Department (Lakhs)"; chart3.height = 9; chart3.width = 20
data3 = Reference(dash, min_col=4, min_row=hdr2, max_row=dept_table_end)
chart3.add_data(data3, titles_from_data=True); chart3.set_categories(cats2)
dash.add_chart(chart3, "G46")

# Chart 4: Attrition risk pie-like bar
from openpyxl.chart import PieChart
chart4 = PieChart(); chart4.title = "Attrition Risk Distribution"; chart4.height = 8; chart4.width = 12
data4 = Reference(dash, min_col=3, min_row=hdr3, max_row=risk_table_end)
cats4 = Reference(dash, min_col=2, min_row=hdr3 + 1, max_row=risk_table_end)
chart4.add_data(data4, titles_from_data=True); chart4.set_categories(cats4)
dash.add_chart(chart4, "G66")

wb.save("/home/claude/proj2/HR_Pay_Experience_Dashboard.xlsx")
print("Saved workbook.")
