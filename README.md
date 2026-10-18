# Manufacturing Equipment Performance Analysis

Analysis of the AI4I 2020 Predictive Maintenance dataset using
Python, Excel, and Power BI to explore equipment failures,
operating conditions, and maintenance priorities.

## Power BI Report

![Equipment failure report](powerbi/dashboard.png)

The interactive report includes:
- KPI cards for total records, failures, and failure rate.
- Failure-rate comparison across equipment types.
- Average tool wear for failed versus non-failed records.
- A machine-type slicer that filters the cards and charts.

## Key Findings

- 339 failures across 10,000 records: a 3.39% failure rate.
- Type L has the highest observed failure rate at 3.92%,
  compared with 2.77% for Type M and 2.09% for Type H.
- Failed records have higher average tool wear:
  143.78 minutes versus 106.69 minutes.

These are descriptive associations, not proof of causation.

## Tools

Python, pandas, matplotlib, openpyxl, Excel, Power BI, and DAX.

## Open the Report

Open `powerbi/equipment_failure_report.pbix` in Power BI Desktop.

To refresh on another computer, update the CSV source location on Power BI
through File → Options and settings → Data source settings.