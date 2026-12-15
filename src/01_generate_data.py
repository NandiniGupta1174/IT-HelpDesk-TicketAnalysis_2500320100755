"""Generate deterministic synthetic IT help-desk tickets with intentional quality issues."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
SEED = 42
ROWS = 500

def main():
    rng = np.random.default_rng(SEED)
    priorities = np.array(["Critical", "High", "Medium", "Low"])
    categories = np.array(["Hardware", "Software", "Network", "Access", "Email", "Other"])
    statuses = np.array(["Open", "In Progress", "Resolved", "Reopened"])
    created = pd.Timestamp("2024-01-01") + pd.to_timedelta(rng.integers(0, 365 * 24 * 60, ROWS), unit="m")
    df = pd.DataFrame({
        "ticket_id": [f"HD-{i:05d}" for i in range(1, ROWS + 1)],
        "created_at": created,
        "priority": rng.choice(priorities, ROWS, p=[.08, .22, .45, .25]),
        "category": rng.choice(categories, ROWS),
        "status": rng.choice(statuses, ROWS, p=[.18, .18, .56, .08]),
        "reopen_count": rng.choice([0, 0, 0, 1, 2], ROWS),
        "assignee": rng.choice(["Service Desk A", "Service Desk B", "Infrastructure", "Applications"], ROWS),
        "channel": rng.choice(["Portal", "Email", "Phone", "Chat"], ROWS),
    })
    response_delay = rng.integers(5, 360, ROWS)
    resolution_delay = rng.integers(1, 96, ROWS)
    df["first_response_at"] = df["created_at"] + pd.to_timedelta(response_delay, unit="m")
    df["resolved_at"] = df["created_at"] + pd.to_timedelta(resolution_delay, unit="h")
    unresolved = df["status"].isin(["Open", "In Progress"])
    df.loc[unresolved, "resolved_at"] = pd.NaT
    df.loc[df["status"].eq("Reopened"), "resolved_at"] = pd.NaT
    # Deliberately inject common source-data defects for cleaning practice.
    df.loc[4, "priority"] = " high "
    df.loc[8, "category"] = "network "
    df.loc[12, "status"] = "in progress"
    df.loc[20, "first_response_at"] = pd.NaT
    df.loc[25, "category"] = None
    df.loc[30, "created_at"] = pd.NaT
    df.loc[35, "reopen_count"] = -1
    df.loc[40, "resolved_at"] = pd.Timestamp("2023-12-31")
    df.loc[45, "ticket_id"] = df.loc[44, "ticket_id"]  # duplicate key
    df.loc[50, "priority"] = "Urgent-ish"  # invalid label
    df.loc[55, "first_response_at"] = df.loc[55, "created_at"] - pd.Timedelta(hours=2)
    RAW.mkdir(parents=True, exist_ok=True)
    df.to_csv(RAW / "tickets.csv", index=False)
    print(f"Generated {len(df)} synthetic rows at {RAW / 'tickets.csv'} (seed={SEED}).")

if __name__ == "__main__":
    main()
