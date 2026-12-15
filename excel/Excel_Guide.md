# Excel route — Power Query, PivotTables and dashboard

1. Open `data/raw/tickets.csv` in Excel using **Data → Get Data → From Text/CSV**.
2. Choose **Transform Data**. Set timestamp columns to Date/Time, ticket_id to Text, reopen_count to Whole Number.
3. Use **Transform → Format → Trim** and **Clean** on priority, category, and status. Standardise case and map accepted labels using Replace Values.
4. Filter duplicate ticket_id values with **Home → Remove Rows → Remove Duplicates** only after retaining a copy of the original query. Record the number removed.
5. Replace invalid category with Other; retain missing created_at records for the quality report but exclude them from time calculations. Do not replace missing resolved_at with a fabricated date.
6. Add a custom column for resolution hours: `Duration.TotalHours([resolved_at]-[created_at])`; guard nulls and negative durations before accepting the result.
7. Load the cleaned query to a table named `Tickets`. Create PivotTables for count by priority, count by category, average resolution hours by priority, and SLA breach count by priority.
8. Insert slicers for Priority, Category, Status, and Created Date; connect slicers to all relevant PivotTables.
9. Add a Dashboard sheet with KPI cells and charts. Label the source as synthetic.

## Cross-check formulas
- Distinct ticket count (Excel 365): `=COUNTA(UNIQUE(Tickets[ticket_id]))`
- Resolved ticket count: `=COUNT(Tickets[resolution_hours])`
- Average resolution hours: `=AVERAGE(Tickets[resolution_hours])`
- Reopened tickets: `=COUNTIF(Tickets[reopen_count],">0")`
- SLA breaches: `=COUNTIF(Tickets[sla_breached],"TRUE")`
- Compare totals by category: PivotTable grand total must equal distinct ticket count after duplicate handling.

The Python business-hours function is the authoritative weekday 09:00–17:00 SLA clock; a basic Excel duration formula is calendar hours and must not be mistaken for business hours.
