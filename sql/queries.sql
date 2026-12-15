-- Oracle SQL analytical queries. Load dimensions before the fact table.
-- Q1: total tickets and lifecycle split.
SELECT status_name, COUNT(*) AS ticket_count
FROM fact_ticket f JOIN dim_status s ON s.status_key=f.status_key
GROUP BY status_name ORDER BY ticket_count DESC;

-- Q2: average resolution time by priority (resolved tickets only).
SELECT p.priority_name, ROUND(AVG(f.resolution_hours),2) AS avg_resolution_hours
FROM fact_ticket f JOIN dim_priority p ON p.priority_key=f.priority_key
WHERE f.resolved_at IS NOT NULL GROUP BY p.priority_name ORDER BY avg_resolution_hours DESC;

-- Q3: SLA breach percentage by priority; null outcomes excluded.
SELECT p.priority_name,
       ROUND(100*SUM(CASE WHEN f.sla_breached='Y' THEN 1 ELSE 0 END) /
       NULLIF(SUM(CASE WHEN f.sla_breached IN ('Y','N') THEN 1 ELSE 0 END),0),2) AS breach_pct
FROM fact_ticket f JOIN dim_priority p ON p.priority_key=f.priority_key
GROUP BY p.priority_name ORDER BY breach_pct DESC;

-- Q4: ticket volume and average resolution by category.
SELECT c.category_name, COUNT(*) ticket_count, ROUND(AVG(f.resolution_hours),2) avg_resolution_hours
FROM fact_ticket f JOIN dim_category c ON c.category_key=f.category_key
GROUP BY c.category_name ORDER BY ticket_count DESC;

-- Q5: reopened tickets by category.
SELECT c.category_name, COUNT(*) reopened_tickets
FROM fact_ticket f JOIN dim_category c ON c.category_key=f.category_key
WHERE f.reopen_count>0 GROUP BY c.category_name ORDER BY reopened_tickets DESC;

-- Q6: weekend-created ticket outcomes.
SELECT f.is_weekend_created, COUNT(*) ticket_count,
       ROUND(AVG(f.resolution_hours),2) avg_resolution_hours,
       SUM(CASE WHEN f.sla_breached='Y' THEN 1 ELSE 0 END) sla_breaches
FROM fact_ticket f GROUP BY f.is_weekend_created;

-- Q7: monthly ticket demand and resolution trend.
SELECT d.calendar_year, d.calendar_month, COUNT(*) ticket_count,
       ROUND(AVG(f.resolution_hours),2) avg_resolution_hours
FROM fact_ticket f JOIN dim_date d ON d.date_key=f.created_date_key
GROUP BY d.calendar_year,d.calendar_month ORDER BY d.calendar_year,d.calendar_month;
