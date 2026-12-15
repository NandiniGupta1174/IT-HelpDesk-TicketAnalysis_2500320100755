"""Create KPI summaries and chart images from the cleaned ticket file."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "clean" / "tickets_clean.csv"
OUT = ROOT / "reports"
CHARTS = OUT / "charts"

def main():
    if not DATA.exists():
        raise FileNotFoundError("Run the generator and cleaning scripts first.")
    df = pd.read_csv(DATA, parse_dates=["created_at", "resolved_at"])
    CHARTS.mkdir(parents=True, exist_ok=True)
    resolved = df[df["resolution_hours"].notna()]
    outcome = df["sla_breached"].dropna().astype(bool)
    kpis = {
        "ticket_volume": int(df["ticket_id"].nunique()),
        "resolved_tickets": int(len(resolved)),
        "unresolved_tickets": int(df["resolved_at"].isna().sum()),
        "average_resolution_hours": round(float(resolved["resolution_hours"].mean()), 2) if len(resolved) else None,
        "sla_breach_percentage": round(float(outcome.mean() * 100), 2) if len(outcome) else None,
        "reopened_tickets": int((df["reopen_count"] > 0).sum()),
        "weekend_created_tickets": int(df["is_weekend_created"].astype(bool).sum()),
    }
    pd.DataFrame([kpis]).to_csv(OUT / "kpi_summary.csv", index=False)
    df.groupby("priority", dropna=False).agg(ticket_count=("ticket_id", "nunique"), avg_resolution_hours=("resolution_hours", "mean"), sla_breach_pct=("sla_breached", lambda x: x.dropna().astype(bool).mean() * 100)).reset_index().to_csv(OUT / "by_priority.csv", index=False)
    df.groupby("category", dropna=False).agg(ticket_count=("ticket_id", "nunique"), avg_resolution_hours=("resolution_hours", "mean"), sla_breach_pct=("sla_breached", lambda x: x.dropna().astype(bool).mean() * 100)).reset_index().to_csv(OUT / "by_category.csv", index=False)
    for field, title, filename in [("priority", "Tickets by Priority", "tickets_by_priority.png"), ("category", "Tickets by Category", "tickets_by_category.png")]:
        counts = df[field].value_counts().sort_values(ascending=False)
        ax = counts.plot(kind="bar", title=title)
        ax.set_xlabel(field.replace("_", " ").title()); ax.set_ylabel("Ticket count")
        plt.tight_layout(); plt.savefig(CHARTS / filename, dpi=140); plt.close()
    if len(resolved):
        monthly = resolved.assign(month=pd.to_datetime(resolved["resolved_at"]).dt.to_period("M").astype(str)).groupby("month").size()
        ax = monthly.plot(kind="line", marker="o", title="Resolved Tickets by Month")
        ax.set_xlabel("Resolution month"); ax.set_ylabel("Resolved ticket count")
        plt.tight_layout(); plt.savefig(CHARTS / "monthly_resolutions.png", dpi=140); plt.close()
    print(kpis)

if __name__ == "__main__":
    main()
