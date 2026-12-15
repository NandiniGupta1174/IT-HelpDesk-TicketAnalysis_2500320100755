# IT Help-Desk Ticket Analysis

Academic analytics project aligned to the ABES IT Help-Desk Ticket Analysis requirements. Uses Python, Oracle SQL, Streamlit, Power BI guidance and Excel.

> Dataset is synthetic (seed 42), not real company data. SLA targets are illustrative.

## Problem and business questions
Analyse tickets to measure average resolution time and SLA breach percentage, and show tickets by priority and category. Consider reopened tickets, missing close times, weekends and data-quality defects.

1. What is total ticket volume and resolved/unresolved split?
2. What is average resolution time for tickets with a valid final close timestamp?
3. What percentage of tickets with a determinable SLA outcome breached the target?
4. Which priorities and categories have the highest volume and longest resolution times?
5. How do reopened and weekend-created tickets affect workload?

## KPI assumptions
- Average resolution time: mean calendar hours from creation to valid final close; unresolved tickets are excluded and counted separately.
- SLA breach %: breached tickets / tickets with a determinable SLA outcome × 100.
- SLA clock: Monday–Friday, 09:00–17:00; weekends pause the clock; public holidays are not modelled.
- Illustrative targets: Critical 4, High 8, Medium 24, Low 40 business hours.
- Fixed analysis cutoff is documented in the cleaner for reproducibility.

## Run in five steps
1. Create and activate a Python virtual environment.
2. Install dependencies: `pip install -r requirements.txt`.
3. Generate data: `python src/01_generate_data.py`.
4. Clean and analyse: `python src/02_clean_data.py && python src/03_analyze.py`.
5. Test and launch: `python -m unittest discover -s tests -v` then `streamlit run app/streamlit_app.py`.

## Structure
`docs/` synopsis, SRS, data dictionary, ER model and report; `src/` generation, cleaning and analysis; `data/raw/` and `data/clean/` CSVs; `sql/` Oracle DDL, seven queries and views; `app/` Streamlit; `powerbi/` DAX and report build guide; `excel/` Power Query/PivotTable guide; `notebooks/` analysis; `tests/` validation; `reports/` generated quality log, KPI exports and charts.

## Data quality
The generator injects duplicate IDs, missing values, inconsistent labels, invalid priority, negative reopen counts and impossible timestamps. Cleaning rules and affected-row counts are written to `reports/data_quality_log.csv`; duplicate ticket keys retain the first occurrence and are logged.

## SQL, Power BI and Excel
Run `sql/schema.sql` in an empty Oracle schema, load dimensions before facts, then run `sql/queries.sql` and `sql/views.sql`. Power BI steps and DAX are in `powerbi/`; build and save the PBIX using Power BI Desktop. Excel steps are in `excel/Excel_Guide.md`.

## AI usage, limitations and demo
AI assistance helped scaffold this repository. Execute scripts, inspect outputs, verify SQL in Oracle and understand each calculation before submission. Do not claim unexecuted tests or invented results. Synthetic results are not operational performance. No demo video has been recorded; add your URL after recording.

## Author
Nandini Gupta
