# Star Schema

```mermaid
erDiagram
  DIM_DATE ||--o{ FACT_TICKET : created_on
  DIM_PRIORITY ||--o{ FACT_TICKET : classified_as
  DIM_CATEGORY ||--o{ FACT_TICKET : belongs_to
  DIM_STATUS ||--o{ FACT_TICKET : currently
  DIM_DATE { int date_key PK }
  DIM_PRIORITY { int priority_key PK string priority_name }
  DIM_CATEGORY { int category_key PK string category_name }
  DIM_STATUS { int status_key PK string status_name }
  FACT_TICKET { string ticket_id PK int created_date_key FK int priority_key FK int category_key FK int status_key FK decimal resolution_hours decimal business_resolution_hours }
```

Fact grain: one row per unique ticket. Measures: ticket count, resolution hours, business resolution hours, reopen count, SLA outcome. Dimensions: creation date, priority, category, and current status.
