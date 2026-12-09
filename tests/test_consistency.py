"""The tables must agree with the anchor table and with each other."""
import numpy as np
import pytest

from fch import config as C
from fch.data import build_all, integer_matrix, ipf, largest_remainder
from fch.quality import clean, make_dirty, profile


@pytest.fixture(scope="module")
def t():
    return build_all()


def test_largest_remainder_sums_exactly():
    parts = largest_remainder(100, [1, 1, 1])
    assert parts.sum() == 100 and sorted(parts) == [33, 33, 34]


def test_integer_matrix_keeps_both_margins():
    rows, cols = [7, 13], [5, 6, 9]
    m = integer_matrix(ipf(np.ones((2, 3)), rows, cols), rows, cols)
    assert m.sum(axis=1).tolist() == rows and m.sum(axis=0).tolist() == cols


def test_anchor_table_is_unchanged(t):
    b = t["branches"]
    assert b["branch"].tolist() == C.BRANCHES
    assert b["patients_2025"].tolist() == C.PATIENTS_2025
    assert b["spend_sar"].tolist() == C.SPEND_SAR
    assert b["insurance_approval_pct"].tolist() == C.INSURANCE_APPROVAL_PCT
    assert b["satisfaction_2025"].tolist() == C.SATISFACTION_2025


def test_clinic_patients_add_up_to_each_branch(t):
    per_branch = t["branch_clinic"].groupby("branch")["patients"].sum()
    assert per_branch.reindex(C.BRANCHES).tolist() == C.PATIENTS_2025


def test_clinic_complaints_match_the_notebook(t):
    assert t["clinics"]["complaints"].tolist() == C.CLINIC_COMPLAINTS_2025


def test_clinic_patients_add_up_to_the_hospital(t):
    assert t["clinics"]["patients"].sum() == sum(C.PATIENTS_2025)


def test_monthly_2025_adds_up_to_the_annual_totals(t):
    m = t["monthly"]
    y25 = m[m["year"] == 2025].groupby("branch")["patients"].sum()
    assert y25.reindex(C.BRANCHES).tolist() == C.PATIENTS_2025
    y24 = m[m["year"] == 2024].groupby("branch")["patients"].sum()
    assert y24.reindex(C.BRANCHES).tolist() == C.PATIENTS_2024


def test_hospital_monthly_is_the_sum_of_branches(t):
    assert t["hospital_monthly"]["patients"].sum() == t["monthly"]["patients"].sum()


def test_surge_months_are_flagged_and_only_them(t):
    hm = t["hospital_monthly"]
    flagged = set(hm.loc[hm["flagged"], "date"].dt.strftime("%Y-%m"))
    assert flagged == set(C.SURGES)


def test_daily_load_adds_up_to_2025(t):
    assert t["daily_clinic_load"]["demand"].sum() == sum(C.PATIENTS_2025)


def test_rates_use_the_same_base(t):
    c = t["clinics"]
    expected = (c["complaints"] / c["patients"] * C.RATE_BASE).round(3)
    assert np.allclose(c["rate"], expected)


def test_publication_rule(t):
    bc = t["branch_clinic"]
    small = (bc["complaints"] < C.MIN_COMPLAINTS) | (bc["patients"] < C.MIN_PATIENTS)
    assert bc.loc[small, "published_rate"].isna().all()
    assert bc.loc[~small, "published_rate"].notna().all()


def test_cleaning_recovers_the_reference(t):
    ref = t["branches"]
    raw = make_dirty(ref)
    before = profile(raw)
    assert before["duplicate_rows"] == 1 and before["missing_values"] == 1
    assert before["invalid_patients"] == 1 and before["unknown_branches"] == 1
    cleaned, log = clean(raw, ref)
    after = profile(cleaned)
    assert all(after[k] == 0 for k in ["duplicate_rows", "missing_values", "invalid_patients", "unknown_branches"])
    assert cleaned["patients_2025"].tolist() == C.PATIENTS_2025
    assert len(log) == 4


def test_yearly_table_matches_the_monthly_table(t):
    m = t["monthly"].groupby(["branch", "year"])["patients"].sum()
    y = t["yearly"].set_index(["branch", "year"])["patients"]
    assert (m.reindex(y.index) == y).all()


def test_yearly_satisfaction_2025_is_the_anchor(t):
    y = t["yearly"]
    assert y.loc[y["year"] == 2025, "satisfaction"].tolist() == C.SATISFACTION_2025


def test_running_total_is_cumulative(t):
    hy = t["hospital_yearly"]
    assert hy["running_total"].tolist() == hy["patients"].cumsum().tolist()
    assert hy.loc[hy["year"] == 2025, "patients"].item() == sum(C.PATIENTS_2025)


def test_branch_share_insight_compares_spend_and_complaints_with_patients(t):
    from fch import analysis as A
    riyadh = A.branch_insights(t, "Riyadh")["share"]
    assert riyadh["ar"] == "نصيب الرياض من الإنفاق (40%) ومن الشكاوى (41%) أكبر من نصيبها من المرضى (37%)."
    assert riyadh["en"] == "Riyadh's share of spend (40%) and of complaints (41%) is larger than its share of patients (37%)."
    khobar = A.branch_insights(t, "Khobar")["share"]
    assert khobar["ar"] == "نصيب الخبر من الإنفاق (26%) أكبر من نصيبها من المرضى (25%)، ونصيبها من الشكاوى (21%) أصغر."
    assert khobar["en"] == ("Khobar's share of spend (26%) is larger than its share of patients (25%); "
                            "its share of complaints (21%) is smaller.")
    abha = A.branch_insights(t, "Abha")["share"]
    assert abha["ar"] == "نصيب أبها من الإنفاق (6%) ومن الشكاوى (8%) أصغر من نصيبها من المرضى (10%)."


def test_rates_round_to_the_same_one_decimal_as_the_raw_counts(t):
    """Stored rates must not be pre-rounded so far that showing one decimal rounds twice (5.748 -> 5.75 -> 5.8)."""
    for name, pat, comp in [("clinics", "patients", "complaints"), ("branch_clinic", "patients", "complaints"),
                            ("branches", "patients_2025", "complaints_2025")]:
        df = t[name]
        col = "complaint_rate" if name == "branches" else "rate"
        exact = df[comp] / df[pat] * C.RATE_BASE
        assert [f"{v:.1f}" for v in df[col]] == [f"{v:.1f}" for v in exact], name
