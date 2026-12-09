"""Build every table of the project from ``fch.config``.

All tables agree with each other by construction:

* branch patients (2025) = sum of that branch's clinic patients
                         = sum of that branch's monthly patients in 2025;
* clinic patients and complaints = sums over the branches;
* hospital monthly figures = sums of the branch monthly figures.

Where the notebook had no figure (clinic mix per branch, monthly split),
the numbers are allocated with a documented rule and a fixed random seed.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from . import config as C


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def largest_remainder(total: int, weights) -> np.ndarray:
    """Split an integer ``total`` in proportion to ``weights``.

    Returns integers that sum exactly to ``total`` (Hamilton's method).
    """
    w = np.asarray(weights, dtype=float)
    if total < 0 or (w < 0).any() or w.sum() <= 0:
        raise ValueError("total must be >= 0 and weights positive")
    exact = total * w / w.sum()
    base = np.floor(exact).astype(int)
    short = int(total - base.sum())
    order = np.argsort(-(exact - base), kind="stable")
    base[order[:short]] += 1
    return base


def ipf(seed: np.ndarray, row_totals, col_totals, iters: int = 500, tol: float = 1e-9) -> np.ndarray:
    """Iterative proportional fitting: scale ``seed`` to the given margins."""
    m = np.asarray(seed, dtype=float).copy()
    r = np.asarray(row_totals, dtype=float)
    c = np.asarray(col_totals, dtype=float)
    if not np.isclose(r.sum(), c.sum()):
        raise ValueError("row and column totals must have the same sum")
    for _ in range(iters):
        m *= (r / m.sum(axis=1))[:, None]
        m *= (c / m.sum(axis=0))[None, :]
        if np.abs(m.sum(axis=1) - r).max() < tol:
            break
    return m


def integer_matrix(fitted: np.ndarray, row_totals, col_totals) -> np.ndarray:
    """Round a fitted matrix to integers that keep both margins exactly.

    Every column but the last is split by largest remainder; the last column
    takes what each row still needs, so the row and column totals both hold.
    """
    rows, cols = fitted.shape
    out = np.zeros((rows, cols), dtype=int)
    for j in range(cols - 1):
        out[:, j] = largest_remainder(int(col_totals[j]), fitted[:, j])
    out[:, -1] = np.asarray(row_totals, dtype=int) - out[:, :-1].sum(axis=1)
    if (out < 0).any():
        raise ValueError("rounding produced a negative cell")
    return out


# ---------------------------------------------------------------------------
# Tables
# ---------------------------------------------------------------------------
def branches_table() -> pd.DataFrame:
    df = pd.DataFrame({
        "branch": C.BRANCHES,
        "branch_ar": [C.BRANCHES_AR[b] for b in C.BRANCHES],
        "lat": [C.COORDS[b][0] for b in C.BRANCHES],
        "lon": [C.COORDS[b][1] for b in C.BRANCHES],
        "patients_2024": C.PATIENTS_2024,
        "patients_2025": C.PATIENTS_2025,
        "spend_sar": C.SPEND_SAR,
        "insurance_approval_pct": C.INSURANCE_APPROVAL_PCT,
        "satisfaction_2024": [round(s - C.SATISFACTION_CHANGE_2024_TO_2025, 1) for s in C.SATISFACTION_2025],
        "satisfaction_2025": C.SATISFACTION_2025,
    })
    df["spend_per_patient"] = (df["spend_sar"] / df["patients_2025"]).round(2)
    df["patients_change_pct"] = ((df["patients_2025"] / df["patients_2024"] - 1) * 100).round(1)
    return df


def clinic_patient_totals() -> np.ndarray:
    """Clinic patients for 2025, rescaled to the hospital total."""
    return largest_remainder(sum(C.PATIENTS_2025), C.CLINIC_PATIENT_WEIGHTS)


def branch_clinic_table(seed: int = C.SEED) -> pd.DataFrame:
    """Patients and complaints for every branch x clinic pair (2025).

    Patients: the hospital-wide clinic mix, varied per branch with a fixed
    random seed, then fitted so both margins match exactly.
    Complaints: each clinic's complaints are shared out in proportion to
    patients x dissatisfaction gap (5 - satisfaction score) of the branch;
    the dental row keeps the notebook's own branch weights.
    """
    rng = np.random.default_rng(seed)
    rows = np.array(C.PATIENTS_2025)
    cols = clinic_patient_totals()
    base = np.outer(rows, cols) / rows.sum()
    noisy = base * rng.lognormal(0.0, 0.25, base.shape)
    patients = integer_matrix(ipf(noisy, rows, cols), rows, cols)

    gap = 5 - np.array(C.SATISFACTION_2025)
    complaints = np.zeros_like(patients)
    for j, clinic in enumerate(C.CLINICS):
        if clinic == "Dental":
            weights = np.array(C.DENTAL_COMPLAINT_WEIGHTS, dtype=float)
        else:
            weights = patients[:, j] * gap * rng.lognormal(0.0, 0.2, len(rows))
        complaints[:, j] = largest_remainder(C.CLINIC_COMPLAINTS_2025[j], weights)

    records = []
    for i, branch in enumerate(C.BRANCHES):
        for j, clinic in enumerate(C.CLINICS):
            records.append({
                "branch": branch,
                "clinic": clinic,
                "clinic_ar": C.CLINICS_AR[clinic],
                "patients": int(patients[i, j]),
                "complaints": int(complaints[i, j]),
            })
    df = pd.DataFrame(records)
    df["rate"] = (df["complaints"] / df["patients"] * C.RATE_BASE).round(3)
    df["published"] = (df["complaints"] >= C.MIN_COMPLAINTS) & (df["patients"] >= C.MIN_PATIENTS)
    df["published_rate"] = df["rate"].where(df["published"])
    return df


def clinics_table(branch_clinic: pd.DataFrame) -> pd.DataFrame:
    df = (branch_clinic.groupby("clinic", sort=False)[["patients", "complaints"]].sum()
          .reindex(C.CLINICS).reset_index())
    df.insert(1, "clinic_ar", [C.CLINICS_AR[c] for c in df["clinic"]])
    df["rate"] = (df["complaints"] / df["patients"] * C.RATE_BASE).round(3)
    df["share_of_patients_pct"] = (df["patients"] / df["patients"].sum() * 100).round(1)
    df["share_of_complaints_pct"] = (df["complaints"] / df["complaints"].sum() * 100).round(1)
    return df


def annual_totals() -> dict:
    """Patients per branch and year: 2024 and 2025 from the notebook,
    2023 back-cast from 2024 with the notebook's expected growth of 6.9%."""
    out = {}
    for i, b in enumerate(C.BRANCHES):
        p24 = C.PATIENTS_2024[i]
        out[b] = {2023: int(round(p24 / (1 + C.GROWTH_2023_TO_2024))), 2024: p24, 2025: C.PATIENTS_2025[i]}
    return out


def yearly_table() -> pd.DataFrame:
    """Patients and satisfaction per branch and year (notebook cells 28-30).

    Patients: the same annual totals as the monthly table.
    Satisfaction: 2025 from the anchor table, earlier years step back by the
    notebook's +0.1 a year.
    """
    totals = annual_totals()
    rows = []
    for i, b in enumerate(C.BRANCHES):
        for y in C.YEARS:
            rows.append({
                "branch": b,
                "year": y,
                "patients": totals[b][y],
                "satisfaction": round(C.SATISFACTION_2025[i] - (2025 - y) * C.SATISFACTION_CHANGE_2024_TO_2025, 1),
            })
    return pd.DataFrame(rows)


def hospital_yearly(yearly: pd.DataFrame) -> pd.DataFrame:
    g = yearly.assign(w=yearly["patients"] * yearly["satisfaction"]).groupby("year")
    out = g[["patients", "w"]].sum().reset_index()
    out["satisfaction"] = (out["w"] / out["patients"]).round(2)
    out["running_total"] = out["patients"].cumsum()
    out["change_pct"] = (out["patients"].pct_change() * 100).round(1)
    return out.drop(columns="w")


def monthly_table() -> pd.DataFrame:
    """Monthly patients per branch, 2023-2025.

    expected = annual total x the branch's seasonal share of that month;
    patients = the same total shared out after the demand surges.
    """
    totals = annual_totals()
    records = []
    for b in C.BRANCHES:
        shape = np.array(C.MONTHLY_SHAPE[b], dtype=float)
        share = shape / shape.sum()
        for y in C.YEARS:
            surge = np.array([C.SURGES.get(f"{y}-{m:02d}", 0.0) for m in range(1, 13)])
            patients = largest_remainder(totals[b][y], shape * (1 + surge))
            expected = totals[b][y] * share
            for m in range(12):
                records.append({
                    "date": pd.Timestamp(y, m + 1, 1),
                    "year": y,
                    "month": m + 1,
                    "branch": b,
                    "patients": int(patients[m]),
                    "expected": round(float(expected[m]), 1),
                    "surge_pct": round(surge[m] * 100, 1),
                })
    return pd.DataFrame(records)


def hospital_monthly(monthly: pd.DataFrame) -> pd.DataFrame:
    hm = (monthly.groupby(["date", "year", "month"], as_index=False)[["patients", "expected"]].sum())
    hm["expected"] = hm["expected"].round(1)
    hm["yoy_growth_pct"] = (hm["patients"].pct_change(12) * 100).round(1)
    hm["excess_pct"] = ((hm["patients"] - hm["expected"]) / hm["expected"] * 100).round(1)
    hm["flagged"] = hm["excess_pct"] > C.EXCESS_THRESHOLD_PCT
    base = hm[hm["year"] == C.YEARS[0]]
    index = dict(zip(base["month"], base["patients"] / base["patients"].mean()))
    hm["seasonal_index"] = hm["month"].map(index).round(3)
    return hm


def daily_clinic_load(hm: pd.DataFrame, clinics: pd.DataFrame, seed: int = C.SEED) -> pd.DataFrame:
    """Simulated daily load per clinic in 2025 (replaces the notebook's
    random 'sales' simulation). Daily patients add up to the monthly totals;
    Friday and Saturday (the Saudi weekend) are quieter."""
    rng = np.random.default_rng(seed + 1)
    weekday_factor = {4: 0.6, 5: 0.85}  # Friday, Saturday
    shares = clinics["patients"].to_numpy(dtype=float)
    shares = shares / shares.sum()
    rows = []
    for _, r in hm[hm["year"] == 2025].iterrows():
        days = pd.date_range(r["date"], periods=r["date"].days_in_month, freq="D")
        w = np.array([weekday_factor.get(d.weekday(), 1.0) for d in days]) * rng.lognormal(0, 0.1, len(days))
        per_day = largest_remainder(int(r["patients"]), w)
        for d, n in zip(days, per_day):
            split = rng.multinomial(int(n), shares)
            for clinic, k in zip(clinics["clinic"], split):
                rows.append({"date": d, "clinic": clinic, "demand": int(k)})
    df = pd.DataFrame(rows)
    cap = (df.groupby("clinic")["demand"].quantile(0.9) / C.TARGET_UTILISATION).apply(np.ceil).astype(int)
    df["capacity"] = df["clinic"].map(cap)
    noise = 1 + rng.normal(0, C.UTILISATION_NOISE, len(df))
    df["utilisation"] = np.clip(df["demand"] / df["capacity"] * noise, 0, 1).round(3)
    return df


def build_all() -> dict:
    """Return every table, keyed by name."""
    branches = branches_table()
    bc = branch_clinic_table()
    clinics = clinics_table(bc)
    per_branch = bc.groupby("branch")[["complaints"]].sum()
    branches["complaints_2025"] = branches["branch"].map(per_branch["complaints"])
    branches["complaint_rate"] = (branches["complaints_2025"] / branches["patients_2025"] * C.RATE_BASE).round(3)
    monthly = monthly_table()
    hm = hospital_monthly(monthly)
    yearly = yearly_table()
    daily = daily_clinic_load(hm, clinics)
    return {
        "branches": branches,
        "clinics": clinics,
        "branch_clinic": bc,
        "monthly": monthly,
        "hospital_monthly": hm,
        "daily_clinic_load": daily,
        "yearly": yearly,
        "hospital_yearly": hospital_yearly(yearly),
    }
