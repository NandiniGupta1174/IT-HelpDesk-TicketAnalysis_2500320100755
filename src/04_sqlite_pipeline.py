"""Load cleaned tickets into a portable SQLite analysis database and export seven query results.

Oracle remains the target database for sql/schema.sql and sql/queries.sql. This SQLite
companion makes local analysis and cross-tool reconciliation possible without Oracle.
Run: python src/04_sqlite_pipeline.py
"""
from pathlib import Path
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "data" / "clean" / "tickets_clean.csv"
DB = ROOT / "data" / "clean" / "helpdesk_analysis.sqlite"
OUT = ROOT / "reports" / "sql"

QUERIES = {
    "q1_status_volume": """SELECT status, COUNT(*) ticket_count FROM tickets GROUP BY status ORDER BY ticket_count DESC""",
    "q2_resolution_by_priority": """SELECT priority, ROUND(AVG(resolution_hours),2) avg_resolution_hours FROM tickets WHERE resolution_hours IS NOT NULL GROUP BY priority ORDER BY avg_resolution_hours DESC""",
    "q3_sla_by_priority": """SELECT priority, ROUND(100.0*SUM(CASE WHEN sla_breached=1 THEN 1 ELSE 0 END)/NULLIF(SUM(CASE WHEN sla_breached IN (0,1) THEN 1 ELSE 0 END),0),2) breach_pct FROM tickets GROUP BY priority""",
    "q4_category_summary": """SELECT category, COUNT(*) ticket_count, ROUND(AVG(resolution_hours),2) avg_resolution_hours FROM tickets GROUP BY category ORDER BY ticket_count DESC""",
    "q5_reopened_by_category": """SELECT category, COUNT(*) reopened_tickets FROM tickets WHERE reopen_count>0 GROUP BY category ORDER BY reopened_tickets DESC""",
    "q6_weekend_outcomes": """SELECT is_weekend_created, COUNT(*) ticket_count, ROUND(AVG(resolution_hours),2) avg_resolution_hours, SUM(CASE WHEN sla_breached=1 THEN 1 ELSE 0 END) sla_breaches FROM tickets GROUP BY is_weekend_created""",
    "q7_monthly_demand": """SELECT strftime('%Y-%m', created_at) ticket_month, COUNT(*) ticket_count, ROUND(AVG(resolution_hours),2) avg_resolution_hours FROM tickets GROUP BY strftime('%Y-%m', created_at) ORDER BY ticket_month"""
}

def main():
    if not CSV.exists():
        raise FileNotFoundError("Clean CSV missing. Run src/01_generate_data.py and src/02_clean_data.py first.")
    df = pd.read_csv(CSV)
    OUT.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB) as conn:
        df.to_sql("tickets", conn, if_exists="replace", index=False)
        for name, query in QUERIES.items():
            pd.read_sql_query(query, conn).to_csv(OUT / f"{name}.csv", index=False)
        sql_total = pd.read_sql_query("SELECT COUNT(*) n FROM tickets", conn).iloc[0, 0]
    python_total = df["ticket_id"].nunique()
    if int(sql_total) != int(python_total):
        raise AssertionError(f"Python/SQL ticket total mismatch: {python_total} != {sql_total}")
    print(f"SQLite database: {DB}")
    print(f"Exported {len(QUERIES)} query result CSVs to {OUT}")
    print(f"PASS: Python distinct tickets ({python_total}) = SQL rows ({sql_total})")

if __name__ == "__main__":
    main()
