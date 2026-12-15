# Power BI Desktop — Model and Report Build

## Model steps
1. Run the Python generator and cleaning pipeline to create `data/clean/tickets_clean.csv`.
2. In Power BI Desktop choose **Home → Get data → Text/CSV** and load the cleaned file.
3. In Power Query confirm data types: IDs/text as Text, timestamps as Date/Time, durations and targets as Decimal Number, reopen_count as Whole Number.
4. Choose **Close & Apply**.
5. Create dimensions from distinct Priority, Category, and Status values (Home → Transform data → Reference query → keep the relevant column → Remove duplicates). Rename the queries `DimPriority`, `DimCategory`, and `DimStatus`.
6. Create `DimDate` using a calendar table (Modeling → New table): `DimDate = CALENDAR(MIN(FactTicket[created_at]), MAX(FactTicket[created_at]))`. Add Year, Month Number, Month Name, and Day Name columns.
7. In Model view create one-to-many, single-direction relationships from each dimension to FactTicket. Match date to the date-only created date column; do not relate timestamp to date directly.
8. Select DimDate and choose **Table tools → Mark as date table → Date**.
9. Add measures from `DAX_Measures.dax`. Format Average Resolution Hours to one decimal and percentage measures as Percentage.

## Three-page report layout
### Page 1 — Overview
- KPI cards: Ticket Volume, Average Resolution Hours, SLA Breach Percentage, Reopened Tickets.
- Line chart: tickets created by month.
- Bar chart: ticket volume by priority.
- Slicers: created date, priority, category.

### Page 2 — Priority & Category
- Clustered bar: ticket count by category and priority.
- Matrix: priority × category with average resolution hours and breach percentage.
- Bar chart: average resolution hours by priority.
- Drill-through page filtered by category or priority; include ticket details and reopen count.

### Page 3 — SLA & Lifecycle
- 100% stacked column: breached vs within-SLA by priority.
- Donut: status distribution.
- Column chart: weekend-created vs weekday-created tickets.
- Table: unresolved and reopened tickets for follow-up.
- Slicers: status, priority, weekend flag.

## Formatting
Use a restrained high-contrast theme, consistent units, descriptive titles, data labels where useful, and avoid red/green as the only distinction. Add a note that the sample is synthetic and SLA targets are illustrative. Save the finished report as `powerbi/IT_HelpDesk_Analysis.pbix` from Power BI Desktop; this repository supplies the model and design instructions, not a prebuilt PBIX binary.
