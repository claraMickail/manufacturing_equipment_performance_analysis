import pandas as pd
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.styles import Font
from openpyxl.chart import BarChart, Reference

# File paths
data_path = Path(r"C:\Projects\process_optimization\data\ai4i+2020+predictive+maintenance+dataset\ai4i2020.csv")
output_path = Path(r"C:\Projects\process_optimization\output\process_optimization_analysis.xlsx")


# Load raw data
df = pd.read_csv(data_path)


# Build summary tables
total_records = len(df)
total_failures = int(df["Machine failure"].sum())
failure_rate = round(df["Machine failure"].mean() * 100, 2)

type_summary = df.groupby("Type").agg(
    total_units=("Machine failure", "count"),
    failures=("Machine failure", "sum"),
    avg_tool_wear=("Tool wear [min]", "mean"),
    avg_rot_speed=("Rotational speed [rpm]", "mean"),
    avg_torque=("Torque [Nm]", "mean")
)
type_summary["failure_rate_percent"] = (
    type_summary["failures"] / type_summary["total_units"] * 100
).round(2)
type_summary = type_summary.round(2)

failure_comparison = df.groupby("Machine failure").agg({
    "Air temperature [K]": "mean",
    "Process temperature [K]": "mean",
    "Rotational speed [rpm]": "mean",
    "Torque [Nm]": "mean",
    "Tool wear [min]": "mean"
}).round(2)

failure_type_counts = (
    df[["TWF", "HDF", "PWF", "OSF", "RNF"]]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)
failure_type_counts.columns = ["Failure Type", "Count"]

# Extra dashboard table: torque comparison
torque_comparison = failure_comparison[["Torque [Nm]"]].reset_index()


# Write sheets
with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
    # Sheet 1
    df.to_excel(writer, sheet_name="Raw Data", index=False)

    # Sheet 2
    type_summary.to_excel(writer, sheet_name="Analysis Results", startrow=0)

    failure_comparison.to_excel(writer, sheet_name="Analysis Results", startrow=7)

    failure_type_counts.to_excel(writer, sheet_name="Analysis Results", startrow=13, index=False)

    # Sheet 3 data area for charts
    dashboard_kpis = pd.DataFrame({
        "Metric": ["Total records", "Total machine failures", "Overall failure rate (%)"],
        "Value": [total_records, total_failures, failure_rate]
    })
    dashboard_kpis.to_excel(writer, sheet_name="Dashboard", startrow=1, startcol=0, index=False)

    type_summary.reset_index()[["Type", "failure_rate_percent"]].to_excel(
        writer, sheet_name="Dashboard", startrow=1, startcol=4, index=False
    )

    failure_comparison.reset_index()[["Machine failure", "Tool wear [min]"]].to_excel(
        writer, sheet_name="Dashboard", startrow=1, startcol=8, index=False
    )

    failure_type_counts.to_excel(
        writer, sheet_name="Dashboard", startrow=12, startcol=4, index=False
    )

    torque_comparison.to_excel(
        writer, sheet_name="Dashboard", startrow=12, startcol=8, index=False
    )


# Open workbook for formatting + charts
wb = load_workbook(output_path)

# Analysis Results formatting
ws_results = wb["Analysis Results"]
ws_results["A1"] = "Failure Summary by Machine Type"
ws_results["A1"].font = Font(bold=True, size=12)

ws_results["A8"] = "Failed vs Non-Failed Machines"
ws_results["A8"].font = Font(bold=True, size=12)

ws_results["A14"] = "Specific Failure Type Counts"
ws_results["A14"].font = Font(bold=True, size=12)

# Dashboard formatting
ws_dash = wb["Dashboard"]
ws_dash["A1"] = "Manufacturing Equipment Performance Dashboard"
ws_dash["A1"].font = Font(bold=True, size=14)

# Widen columns a bit
for col, width in {
    "A": 22, "B": 18, "C": 18, "D": 18,
    "E": 18, "F": 18, "G": 18, "H": 18,
    "I": 18, "J": 18, "K": 18
}.items():
    ws_dash.column_dimensions[col].width = width


# Chart 1: Failure rate by machine type
# Data at E2:F5
chart1 = BarChart()
chart1.title = "Failure Rate by Machine Type"
chart1.y_axis.title = "Failure Rate (%)"
chart1.x_axis.title = "Machine Type"

data1 = Reference(ws_dash, min_col=6, min_row=2, max_row=5)   # failure_rate_percent
cats1 = Reference(ws_dash, min_col=5, min_row=3, max_row=5)   # Type values only
chart1.add_data(data1, titles_from_data=True)
chart1.set_categories(cats1)
chart1.height = 7
chart1.width = 11
ws_dash.add_chart(chart1, "A6")


# Chart 2: Tool wear failed vs non-failed
# Data at I2:J4
chart2 = BarChart()
chart2.title = "Tool Wear: Failed vs Non-Failed"
chart2.y_axis.title = "Tool Wear (min)"
chart2.x_axis.title = "Machine Failure"

data2 = Reference(ws_dash, min_col=10, min_row=2, max_row=4)
cats2 = Reference(ws_dash, min_col=9, min_row=3, max_row=4)
chart2.add_data(data2, titles_from_data=True)
chart2.set_categories(cats2)
chart2.height = 7
chart2.width = 11
ws_dash.add_chart(chart2, "L6")


# Chart 3: Specific failure type counts
# Data at E13:F18
chart3 = BarChart()
chart3.title = "Specific Failure Type Counts"
chart3.y_axis.title = "Count"
chart3.x_axis.title = "Failure Type"

data3 = Reference(ws_dash, min_col=6, min_row=13, max_row=18)
cats3 = Reference(ws_dash, min_col=5, min_row=14, max_row=18)
chart3.add_data(data3, titles_from_data=True)
chart3.set_categories(cats3)
chart3.height = 7
chart3.width = 11
ws_dash.add_chart(chart3, "A22")


# Chart 4: Torque failed vs non-failed
# Data at I13:J15
chart4 = BarChart()
chart4.title = "Torque: Failed vs Non-Failed"
chart4.y_axis.title = "Torque (Nm)"
chart4.x_axis.title = "Machine Failure"

data4 = Reference(ws_dash, min_col=10, min_row=13, max_row=15)
cats4 = Reference(ws_dash, min_col=9, min_row=14, max_row=15)
chart4.add_data(data4, titles_from_data=True)
chart4.set_categories(cats4)
chart4.height = 7
chart4.width = 11
ws_dash.add_chart(chart4, "L22")

# Key takeaways
ws_dash["A19"] = "Key takeaways:"
ws_dash["A19"].font = Font(bold=True)
ws_dash["A20"] = f"• Overall failure rate: {failure_rate}%"
ws_dash["A21"] = "• Type L machines had the highest failure rate"
ws_dash["A22"] = "• Failed machines showed higher tool wear and torque"
ws_dash["A23"] = "• HDF was the most common specific failure type"

# Save workbook
wb.save(output_path)

print(f"Dashboard workbook updated: {output_path}")
