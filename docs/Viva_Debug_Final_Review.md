# Viva, Debugging and Final Review

## Viva questions (P18)
1. What is the grain of the fact table? One row per unique ticket.
2. Why use a star schema? It separates ticket measures from descriptive dimensions for simpler reporting.
3. How is average resolution time calculated? Mean calendar hours from creation to valid final close; unresolved tickets are excluded.
4. Why is SLA time not the same as resolution time? SLA uses weekday business hours only.
5. How are weekends handled? The business-hours SLA clock pauses on weekends.
6. How are reopened tickets represented? As one ticket row with reopen_count greater than zero.
7. Why preserve null resolved_at values? A close timestamp must not be fabricated.
8. What is the SLA denominator? Tickets with a determinable outcome: resolved or overdue unresolved tickets.
9. Why create a data-quality log? To audit the rule and number of rows affected.
10. Why use synthetic data? It is reproducible and avoids exposing real service desk records.

## Debugging guide (P19)
- File not found: run commands from the repository root and generate raw data before cleaning.
- Missing package: activate the project virtual environment and install requirements.txt.
- Timestamp parsing issue: inspect source formats and nulls; document any coercion rule.
- Oracle invalid identifier: confirm table/column names and run schema DDL before queries.
- Dashboard cannot find cleaned CSV: run generator and cleaner, then restart Streamlit.
- KPI mismatch: confirm identical ticket grain, filters, null handling, SLA denominator and business-hours rules across tools.

## Final evaluator checklist (P20)
- [ ] Problem statement, four measurable objectives and five business questions.
- [ ] Synopsis, scope, tools, deliverables and six-week plan.
- [ ] SRS functional/non-functional requirements and acceptance criteria.
- [ ] Generator run; raw dataset inspected.
- [ ] Data dictionary matches generated columns.
- [ ] Cleaner run; quality log reviewed; no unexplained row loss.
- [ ] ER/star schema and Oracle DDL reviewed.
- [ ] Seven SQL queries and views executed; totals reconciled.
- [ ] Python KPIs, summaries and charts generated.
- [ ] Notebook executed top-to-bottom; insights use actual output values.
- [ ] Streamlit filters, KPI tiles and charts checked.
- [ ] Power BI relationships, date table, DAX, slicers and drill-through completed; PBIX saved.
- [ ] Excel Power Query, PivotTables, slicers and reconciliation formulas completed.
- [ ] Tests executed; reports/test_results.csv reviewed.
- [ ] README and report updated with measured results.
- [ ] Demo video recorded and link added.
- [ ] No credentials or real personal ticket data committed.
