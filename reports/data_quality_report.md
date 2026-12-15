# Data Quality Report

## Source and method
The source is synthetic and generated with seed 42. The generator intentionally injects duplicate IDs, missing category/response/creation values, inconsistent text labels, invalid priority, negative reopen count, response-before-creation, and close-before-creation cases.

## Cleaning rules
| Issue | Rule | Treatment |
|---|---|---|
| Priority/category/status casing and whitespace | Trim, lowercase, map to canonical labels | Invalid priority remains null; invalid category becomes Other; invalid status becomes Open |
| Negative reopen count | Clip to zero | Ticket retained |
| Missing created timestamp | Keep row; exclude from time-based calculations | No timestamp invented |
| First response before creation | Null the response timestamp | Ticket retained |
| Close before creation | Null the close timestamp | Ticket treated as unresolved for resolution KPI |
| Duplicate ticket ID | Keep first source occurrence | Later duplicate counted in quality log |
| Missing close time | Preserve null | No fabricated resolution time |

## Outputs
Run the pipeline to produce `reports/data_quality_log.csv`. It records issue, rule_applied, and rows_affected for each rule. Counts are generated from the actual run; they are intentionally not hard-coded here.
