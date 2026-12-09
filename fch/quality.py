"""Data-quality walkthrough (notebook cells 5-7).

``make_dirty`` copies the branch table and plants four typical problems;
``profile`` finds them; ``clean`` fixes them by looking each record up in
the reference table through its key.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from . import config as C

PLACEHOLDER = 999  # a placeholder typed in place of a real patient count
COLUMNS = ["record_id", "branch", "patients_2025", "spend_sar", "insurance_approval_pct", "satisfaction_2025"]


def make_dirty(reference: pd.DataFrame) -> pd.DataFrame:
    raw = reference[COLUMNS[1:]].copy()
    raw.insert(0, "record_id", range(1, len(raw) + 1))
    raw["spend_sar"] = raw["spend_sar"].astype(float)
    raw.loc[0, "spend_sar"] = np.nan                # missing value (Riyadh)
    raw.loc[3, "patients_2025"] = PLACEHOLDER       # placeholder value (Abha)
    raw.loc[2, "branch"] = "GCC"                    # unknown category (Khobar)
    raw = pd.concat([raw, raw.iloc[[1]]], ignore_index=True)  # duplicate (Jeddah)
    return raw


def profile(df: pd.DataFrame) -> dict:
    return {
        "rows": len(df),
        "unique_keys": int(df["record_id"].nunique()),
        "duplicate_rows": int(df.duplicated().sum()),
        "missing_values": int(df.isna().sum().sum()),
        "invalid_patients": int((df["patients_2025"] == PLACEHOLDER).sum()),
        "unknown_branches": int((~df["branch"].isin(C.BRANCHES)).sum()),
    }


def clean(raw: pd.DataFrame, reference: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    """Return the cleaned table and a log line for each kind of fix."""
    log = []
    df = raw.drop_duplicates().copy()
    log.append(f"Dropped {len(raw) - len(df)} duplicate row(s).")

    ref = reference.assign(record_id=range(1, len(reference) + 1)).set_index("record_id")

    bad = df["patients_2025"] == PLACEHOLDER
    df.loc[bad, "patients_2025"] = df.loc[bad, "record_id"].map(ref["patients_2025"])
    log.append(f"Replaced {int(bad.sum())} placeholder patient count(s) ({PLACEHOLDER}) from the reference.")

    unknown = ~df["branch"].isin(C.BRANCHES)
    df.loc[unknown, "branch"] = df.loc[unknown, "record_id"].map(ref["branch"])
    log.append(f"Restored {int(unknown.sum())} unknown branch name(s) through the record key.")

    missing = df["spend_sar"].isna()
    df.loc[missing, "spend_sar"] = df.loc[missing, "record_id"].map(ref["spend_sar"])
    log.append(f"Filled {int(missing.sum())} missing spend value(s) from the reference.")

    df["spend_sar"] = df["spend_sar"].astype(int)
    df["patients_2025"] = df["patients_2025"].astype(int)
    return df.reset_index(drop=True), log
