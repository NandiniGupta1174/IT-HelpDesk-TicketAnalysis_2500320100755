# Data Dictionary

| Table | Column | Type | Description | Example / rule |
|---|---|---|---|---|
| tickets | ticket_id | string | Unique ticket identifier | HD-00001; unique |
| tickets | created_at | datetime | Ticket creation timestamp | ISO timestamp; required |
| tickets | first_response_at | datetime | First agent response | Nullable; not before creation |
| tickets | resolved_at | datetime | Final resolution/close timestamp | Nullable for unresolved tickets |
| tickets | priority | category | Normalised urgency | Critical, High, Medium, Low |
| tickets | category | category | Issue classification | Hardware, Software, Network, Access, Email, Other |
| tickets | status | category | Current lifecycle state | Open, In Progress, Resolved, Reopened |
| tickets | reopen_count | integer | Number of reopen events | Integer >= 0 |
| tickets | assignee | string | Assigned support group/person label | Synthetic label |
| tickets | channel | category | Intake channel | Portal, Email, Phone, Chat |
| tickets | resolution_hours | decimal | Calendar hours from creation to final close | Null if no valid close |
| tickets | business_resolution_hours | decimal | Weekday 09:00–17:00 hours from creation to close | Null if unresolved |
| tickets | sla_target_business_hours | decimal | Priority SLA target | Critical 4, High 8, Medium 24, Low 40 |
| tickets | sla_breached | boolean | SLA breach flag | True/False; null if not yet due |
| tickets | is_weekend_created | boolean | Created Saturday or Sunday | True/False |

## KPI definitions
- **Ticket volume:** count of distinct cleaned ticket IDs.
- **Average resolution time:** arithmetic mean of calendar resolution hours for tickets with valid final close timestamps. Unresolved tickets are excluded and reported separately.
- **SLA breach percentage:** breached tickets divided by tickets with a determinable SLA outcome (resolved tickets plus unresolved tickets overdue at the fixed analysis cutoff), multiplied by 100.
- **Reopen rate:** tickets with reopen_count greater than zero divided by all tickets, multiplied by 100.
- **Weekend-created tickets:** tickets created Saturday or Sunday; these remain in the dataset. Business-hour SLA clock pauses outside Monday–Friday 09:00–17:00.
