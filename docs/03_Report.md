# Final Project Report — IT Help-Desk Ticket Analysis

## Abstract
A reproducible analytical workflow for synthetic help-desk tickets covering generation, cleaning, SLA metrics, SQL analysis and dashboard specifications.

## Problem
Service teams need consistent measures of ticket demand and service performance. This project measures average resolution time, SLA breach percentage and ticket distribution by priority/category, while exposing reopened and unresolved work.

## Data and cleaning
Synthetic records are generated with seed 42. Injected defects include duplicate IDs, missing/inconsistent values, invalid labels and impossible timestamps. Cleaning rules are documented in `reports/data_quality_report.md`; actual row counts are exported to `reports/data_quality_log.csv`.

## Design and implementation
The star schema contains a ticket-grain fact table and Date, Priority, Category and Status dimensions. Python generates, cleans and analyses data; Oracle SQL provides DDL, seven queries and KPI views; Streamlit supplies interactive filters and KPI tiles. Power BI DAX/report instructions and an Excel Power Query/PivotTable guide are included.

## Results
Run the pipeline and populate this table from `reports/kpi_summary.csv`. Do not enter estimates.

| KPI | Actual result |
|---|---|
| Ticket volume | To be populated from run |
| Average resolution hours | To be populated from run |
| SLA breach percentage | To be populated from run |
| Reopened tickets | To be populated from run |
| Unresolved tickets | To be populated from run |

## Insights and recommendations
Use priority/category exports to identify high-volume or slow-resolution segments. Review reopened tickets for recurring patterns. Monitor unresolved overdue tickets separately from tickets whose SLA deadline has not passed.

## Testing
Run `python -m unittest discover -s tests -v`. Record the actual PASS/FAIL output before submission. Tests cover unique keys, required attributes, valid ranges, dimension membership and fact-row control totals.

## Limitations
The dataset is synthetic; SLA targets and weekday hours are illustrative. Public holidays and timezone changes are not modelled. A PBIX must be created in Power BI Desktop.

## Conclusion
The repository provides an auditable academic baseline. Operational recommendations require approved service-desk data and an agreed SLA policy.

## References
- https://pandas.pydata.org/docs/
- https://docs.streamlit.io/
- https://docs.oracle.com/en/database/oracle/oracle-database/
- https://learn.microsoft.com/power-bi/
