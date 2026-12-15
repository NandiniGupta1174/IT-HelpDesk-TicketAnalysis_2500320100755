# Software Requirements Specification

## 1. Introduction
The system analyses IT help-desk tickets to support service-desk performance monitoring. It is an academic analytics project, not a live ticketing application.

## 2. Overall description
### Users
- Student analyst: generates, cleans, analyses, and validates data.
- Service-desk manager: reviews ticket volume, resolution performance, and SLA exceptions.
- Evaluator: checks reproducibility, definitions, SQL, tests, and documented assumptions.

### Assumptions
- Ticket IDs identify individual source records; duplicate IDs are treated as data-quality defects.
- All timestamps are interpreted in one consistent local timezone; no timezone conversion is inferred.
- SLA targets are illustrative and configurable, not an employer's contractual policy.
- Business hours are Monday–Friday, 09:00–17:00; public holidays are not modelled.
- Resolved-ticket average resolution time uses valid final close timestamps only.
- Breach rate denominator includes resolved tickets and unresolved tickets whose SLA deadline has passed at the analysis cutoff. Open tickets not yet due are not breaches.

### Constraints
- Synthetic dataset only; results must not be represented as real service-desk performance.
- Oracle SQL scripts are provided; SQLite is used only for portable automated query tests if desired.
- Power BI Desktop report and Excel PivotTables require manual creation in their respective applications.

## 3. Functional requirements
| ID | Requirement | Priority |
|---|---|---|
| FR1 | Generate a deterministic ticket dataset with a fixed seed. | Must |
| FR2 | Preserve source rows and log every cleaning rule and affected-row count. | Must |
| FR3 | Standardise category, priority, and status labels. | Must |
| FR4 | Flag duplicate IDs, missing required values, invalid timestamps, and negative durations. | Must |
| FR5 | Calculate calendar resolution hours and weekday business-hours resolution. | Must |
| FR6 | Identify reopened tickets and unresolved tickets without fabricating close times. | Must |
| FR7 | Calculate priority-specific SLA targets and breach flags. | Must |
| FR8 | Produce ticket summaries by priority and category. | Must |
| FR9 | Provide SQL DDL, analytical queries, and reusable views. | Must |
| FR10 | Provide an interactive dashboard with filters and KPI tiles. | Should |
| FR11 | Provide Power BI DAX and report-layout instructions. | Should |
| FR12 | Provide Excel Power Query, PivotTable, and reconciliation guidance. | Should |
| FR13 | Run automated data-quality and cross-total tests. | Must |

## 4. Non-functional requirements
| ID | Requirement | Measurement |
|---|---|---|
| NFR1 | Reproducibility | Same seed produces the same source records. |
| NFR2 | Traceability | Every cleaning action is counted in data_quality_log.csv. |
| NFR3 | Data integrity | No duplicate ticket key or invalid dimension relationship in cleaned output. |
| NFR4 | Explainability | KPI formulas, SLA targets, and exclusions are documented. |
| NFR5 | Usability | Dashboard exposes priority/category/date filters and labels units. |
| NFR6 | Portability | Scripts run from repository root with documented Python dependencies. |
| NFR7 | Safety | No credentials or real personal data are committed. |

## 5. Data requirements
Ticket grain: one row per ticket. Required fields: ticket_id, created_at, priority, category, status. Optional lifecycle fields: first_response_at, resolved_at, reopen_count, assignee, channel. Derived fields include resolution_hours, business_resolution_hours, sla_target_business_hours, sla_breached, created_weekday, and is_weekend_created.

Dimensions: Date, Priority, Category, Status. Fact: one row per ticket.

## 6. Acceptance criteria
- Generator uses a fixed seed and writes CSV to data/raw.
- Cleaning writes a cleaned ticket file and a row-counted quality log; no unexplained row drops.
- Resolution-time and SLA calculations handle weekends, reopened tickets, and missing close times.
- Average resolution time and SLA breach percentage are explicitly defined.
- Python and SQL totals can be reconciled on the same cleaned data.
- Tests cover unique keys, required fields, valid ranges, dimension matches, and cross-total equality.
- Dashboard includes four KPI tiles, at least three charts, and filters.
