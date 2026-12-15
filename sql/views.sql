CREATE OR REPLACE VIEW vw_ticket_kpis AS
SELECT COUNT(*) AS ticket_volume,
       SUM(CASE WHEN resolved_at IS NOT NULL THEN 1 ELSE 0 END) AS resolved_tickets,
       ROUND(AVG(CASE WHEN resolved_at IS NOT NULL THEN resolution_hours END),2) AS avg_resolution_hours,
       ROUND(100*SUM(CASE WHEN sla_breached='Y' THEN 1 ELSE 0 END) /
         NULLIF(SUM(CASE WHEN sla_breached IN ('Y','N') THEN 1 ELSE 0 END),0),2) AS sla_breach_percentage,
       SUM(CASE WHEN reopen_count>0 THEN 1 ELSE 0 END) AS reopened_tickets
FROM fact_ticket;

CREATE OR REPLACE VIEW vw_ticket_priority AS
SELECT p.priority_name, COUNT(*) ticket_count,
       ROUND(AVG(f.resolution_hours),2) avg_resolution_hours,
       SUM(CASE WHEN f.sla_breached='Y' THEN 1 ELSE 0 END) sla_breaches
FROM fact_ticket f JOIN dim_priority p ON p.priority_key=f.priority_key
GROUP BY p.priority_name;
