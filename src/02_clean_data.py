"""Clean generated ticket data while retaining an auditable row-level quality log."""
from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "tickets.csv"
CLEAN = ROOT / "data" / "clean"
LOG = ROOT / "reports" / "data_quality_log.csv"
PRIORITY_MAP = {"critical": "Critical", "high": "High", "medium": "Medium", "low": "Low"}
CATEGORY_MAP = {x.lower(): x for x in ["Hardware", "Software", "Network", "Access", "Email", "Other"]}
STATUS_MAP = {x.lower(): x for x in ["Open", "In Progress", "Resolved", "Reopened"]}
SLA = {"Critical": 4.0, "High": 8.0, "Medium": 24.0, "Low": 40.0}
CUTOFF = pd.Timestamp("2025-01-01 00:00:00")

def business_hours(start, end):
    """Count overlap with weekdays 09:00-17:00; weekends and off-hours pause the SLA clock."""
    if pd.isna(start) or pd.isna(end) or end < start:
        return np.nan
    total = 0.0
    day = start.normalize()
    while day <= end.normalize():
        if day.weekday() < 5:
            left = max(start, day + pd.Timedelta(hours=9))
            right = min(end, day + pd.Timedelta(hours=17))
            if right > left:
                total += (right - left).total_seconds() / 3600
        day += pd.Timedelta(days=1)
    return round(total, 3)

def main():
    if not RAW.exists():
        raise FileNotFoundError(f"{RAW} not found. Run python src/01_generate_data.py first.")
    df = pd.read_csv(RAW, parse_dates=["created_at", "first_response_at", "resolved_at"])
    log = []
    def record(issue, rule, count):
        log.append({"issue": issue, "rule_applied": rule, "rows_affected": int(count)})
    before = len(df)
    df["ticket_id"] = df["ticket_id"].astype("string").str.strip()
    raw_priority = df["priority"].astype("string").str.strip().str.lower()
    mapped_priority = raw_priority.map(PRIORITY_MAP)
    invalid_priority = mapped_priority.isna()
    df["priority"] = mapped_priority.fillna("Medium")
    record("priority labels", "Trim and map known values; unknown or missing values default to Medium and are counted.", invalid_priority.sum())
    df["category"] = df["category"].astype("string").str.strip().str.lower().map(CATEGORY_MAP)
    record("category labels", "Trim and standardise known categories; unknown or missing categories become Other.", df["category"].isna().sum())
    df["category"] = df["category"].fillna("Other")
    df["status"] = df["status"].astype("string").str.strip().str.lower().map(STATUS_MAP)
    record("status labels", "Trim and standardise known lifecycle statuses; unknown values become missing.", df["status"].isna().sum())
    df["status"] = df["status"].fillna("Open")
    df["reopen_count"] = pd.to_numeric(df["reopen_count"], errors="coerce").fillna(0).clip(lower=0).astype(int)
    record("negative reopen count", "Replace invalid/negative reopen counts with zero.", (pd.to_numeric(pd.read_csv(RAW)["reopen_count"], errors="coerce") < 0).sum())
    invalid_created = df["created_at"].isna()
    record("missing creation timestamp", "Retain row but exclude it from time-based KPIs; timestamp remains null.", invalid_created.sum())
    invalid_response = df["first_response_at"].notna() & (df["first_response_at"] < df["created_at"])
    df.loc[invalid_response, "first_response_at"] = pd.NaT
    record("response before creation", "Set impossible first-response timestamps to null.", invalid_response.sum())
    invalid_close = df["resolved_at"].notna() & ((df["resolved_at"] < df["created_at"]) | df["created_at"].isna())
    df.loc[invalid_close, "resolved_at"] = pd.NaT
    record("close before creation", "Set impossible close timestamps to null; do not discard ticket.", invalid_close.sum())
    duplicates = df["ticket_id"].duplicated(keep="first")
    record("duplicate ticket key", "Keep first occurrence for analytical grain and log later duplicate rows.", duplicates.sum())
    df = df.loc[~duplicates].copy()
    df["resolution_hours"] = (df["resolved_at"] - df["created_at"]).dt.total_seconds() / 3600
    df["business_resolution_hours"] = [business_hours(a, b) for a, b in zip(df["created_at"], df["resolved_at"])]
    df["sla_target_business_hours"] = df["priority"].map(SLA)
    df["is_weekend_created"] = df["created_at"].dt.dayofweek.ge(5).fillna(False)
    df["created_weekday"] = df["created_at"].dt.day_name()
    df["sla_breached"] = pd.Series(pd.NA, index=df.index, dtype="boolean")
    resolved = df["resolved_at"].notna() & df["sla_target_business_hours"].notna()
    df.loc[resolved, "sla_breached"] = df.loc[resolved, "business_resolution_hours"] > df.loc[resolved, "sla_target_business_hours"]
    unresolved_due = df["resolved_at"].isna() & df["created_at"].notna() & (df["status"].isin(["Open", "In Progress", "Reopened"]))
    elapsed = [business_hours(a, CUTOFF) if pd.notna(a) else np.nan for a in df.loc[unresolved_due, "created_at"]]
    due_idx = df.index[unresolved_due]
    overdue = pd.Series(elapsed, index=due_idx) > df.loc[due_idx, "sla_target_business_hours"]
    df.loc[due_idx, "sla_breached"] = overdue.fillna(False).astype(bool)
    CLEAN.mkdir(parents=True, exist_ok=True)
    (ROOT / "reports").mkdir(exist_ok=True)
    df.to_csv(CLEAN / "tickets_clean.csv", index=False)
    pd.DataFrame(log).to_csv(LOG, index=False)
    print(f"Rows: {before} source, {len(df)} retained after duplicate-key handling.")
    print(f"Clean file: {CLEAN / 'tickets_clean.csv'}")
    print(f"Quality log: {LOG}")

if __name__ == "__main__":
    main()
