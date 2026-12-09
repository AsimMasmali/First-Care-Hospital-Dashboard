"""Answers, headline figures and one-line insights, computed from the tables."""
from __future__ import annotations

import numpy as np
import pandas as pd

from . import config as C

MONTHS_EN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MONTHS_EN_LONG = ["January", "February", "March", "April", "May", "June", "July",
                  "August", "September", "October", "November", "December"]
MONTHS_AR = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو",
             "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]

METRICS = ["patients_2025", "spend_sar", "satisfaction_2025", "insurance_approval_pct"]


def fmt(n, digits=0) -> str:
    return f"{n:,.{digits}f}"


def weighted(values, weights) -> float:
    return float(np.average(np.asarray(values, float), weights=np.asarray(weights, float)))


def kpis(t: dict) -> dict:
    b, c, hm = t["branches"], t["clinics"], t["hospital_monthly"]
    p25, p24 = int(b["patients_2025"].sum()), int(b["patients_2024"].sum())
    y25 = hm[hm["year"] == 2025]
    peak = y25.loc[y25["patients"].idxmax()]
    return {
        "patients_2025": p25,
        "patients_2024": p24,
        "patients_change_pct": round((p25 / p24 - 1) * 100, 1),
        "spend_sar": int(b["spend_sar"].sum()),
        "spend_per_patient": round(b["spend_sar"].sum() / p25, 2),
        "satisfaction_2025": round(weighted(b["satisfaction_2025"], b["patients_2025"]), 2),
        "satisfaction_2024": round(weighted(b["satisfaction_2024"], b["patients_2024"]), 2),
        "insurance_approval_pct": round(weighted(b["insurance_approval_pct"], b["patients_2025"]), 1),
        "complaints": int(c["complaints"].sum()),
        "complaint_rate": round(c["complaints"].sum() / p25 * C.RATE_BASE, 2),
        "branches": len(b),
        "clinics": len(c),
        "peak_month": int(peak["month"]),
        "peak_patients": int(peak["patients"]),
        "flagged_months": hm.loc[hm["flagged"], "date"].dt.strftime("%Y-%m").tolist(),
    }


def correlations(branches: pd.DataFrame) -> pd.DataFrame:
    return branches[METRICS].corr().round(2)


def questions(branches: pd.DataFrame) -> pd.DataFrame:
    """The six questions of the analysis plan (notebook cell 2), answered."""
    b = branches.set_index("branch")
    r = correlations(branches)
    share = b["patients_2025"] / b["patients_2025"].sum() * 100
    top = lambda col: b[col].idxmax()
    rows = [
        ("Who visits the most?", f"{top('patients_2025')}: {fmt(b['patients_2025'].max())} patients ({share.max():.1f}% of the hospital)."),
        ("Who spends the most?", f"{top('spend_sar')}: SAR {fmt(b['spend_sar'].max())}; per patient {top('spend_per_patient')} is also highest (SAR {b['spend_per_patient'].max():.2f})."),
        ("Who has the highest satisfaction?", f"{top('satisfaction_2025')}: {b['satisfaction_2025'].max():.1f} / 5."),
        ("Who has the most insurance approval?", f"{top('insurance_approval_pct')}: {b['insurance_approval_pct'].max()}%."),
        ("Do more patients relate to higher spending?", f"Yes: r = {r.loc['patients_2025', 'spend_sar']:.2f} across the 4 branches."),
        ("Does spending relate to satisfaction?", f"Inversely: r = {r.loc['spend_sar', 'satisfaction_2025']:.2f}; busier, higher-spend branches score lower (4 points, not causal)."),
    ]
    return pd.DataFrame(rows, columns=["Question", "Answer"])


def bill_stats() -> dict:
    s = pd.Series(C.SAMPLE_BILLS_SAR, dtype=float)
    return {"mean": s.mean(), "median": s.median(), "std": round(s.std(), 2)}


def load_correlations(daily: pd.DataFrame) -> dict:
    """Clinic-day points against weekly totals (notebook cell 13)."""
    day = daily.groupby("date").agg(patients=("demand", "sum"), utilisation=("utilisation", "mean"))
    points = daily.merge(day[["patients"]], left_on="date", right_index=True)
    weekly = day.resample("W").agg({"patients": "sum", "utilisation": "mean"})
    return {
        "clinic_day": round(points["patients"].corr(points["utilisation"]), 2),
        "weekly": round(weekly["patients"].corr(weekly["utilisation"]), 2),
    }


# ---------------------------------------------------------------------------
# One-line insights for the dashboard (Arabic and English)
# ---------------------------------------------------------------------------
def overall_insights(t: dict) -> dict:
    b, c, hm = t["branches"], t["clinics"], t["hospital_monthly"]
    k = kpis(t)
    exact = b.set_index("branch")["patients_2025"] / k["patients_2025"] * 100
    share = exact.round(0)
    big3 = exact.drop("Abha").sum()
    em = c.set_index("clinic").loc["Emergency"]
    top_rate = c.loc[c["rate"].idxmax()]
    worst_sat = b.loc[b["satisfaction_2025"].idxmin()]
    best_ins, low_ins = b.loc[b["insurance_approval_pct"].idxmax()], b.loc[b["insurance_approval_pct"].idxmin()]
    m = k["peak_month"] - 1
    surge = hm[hm["flagged"]]
    oct_ex = surge[surge["month"] == 10]["excess_pct"].mean()
    ar_b = lambda name: C.BRANCHES_AR[name]
    return {
        "patients": {
            "ar": f"الرياض تستقبل {share['Riyadh']:.0f}% من المرضى، وأبها {share['Abha']:.0f}% فقط.",
            "en": f"Riyadh sees {share['Riyadh']:.0f}% of all patients; Abha only {share['Abha']:.0f}%.",
        },
        "trend": {
            "ar": f"الذروة في {MONTHS_AR[m]} كل عام، وتجاوز أكتوبر في 2024 و2025 المتوقعَ بنحو {oct_ex:.0f}%.",
            "en": f"Demand peaks every {MONTHS_EN_LONG[m]}; October 2024 and 2025 ran about {oct_ex:.0f}% above expected.",
        },
        "satisfaction": {
            "ar": f"ارتفع الرضا 0.1 درجة في كل فرع، وبقيت {ar_b(worst_sat['branch'])} الأدنى بـ{worst_sat['satisfaction_2025']:.1f} مع أنها الأكبر.",
            "en": f"Satisfaction rose 0.1 points everywhere; {worst_sat['branch']} stays lowest at {worst_sat['satisfaction_2025']:.1f} despite being the largest.",
        },
        "clinics": {
            "ar": (f"الطوارئ مصدر {em['share_of_complaints_pct']:.0f}% من الشكاوى، وفيها أعلى معدل: {top_rate['rate']:.1f} لكل ألف مريض."
                   if top_rate["clinic"] == "Emergency" else
                   f"الطوارئ مصدر {em['share_of_complaints_pct']:.0f}% من الشكاوى، وأعلى معدل في {top_rate['clinic_ar']}: {top_rate['rate']:.1f} لكل ألف مريض."),
            "en": (f"Emergency drives {em['share_of_complaints_pct']:.0f}% of complaints and has the top rate: {top_rate['rate']:.1f} per 1,000 patients."
                   if top_rate["clinic"] == "Emergency" else
                   f"Emergency drives {em['share_of_complaints_pct']:.0f}% of complaints; the top rate is {top_rate['clinic']}, {top_rate['rate']:.1f} per 1,000 patients."),
        },
        "insurance": {
            "ar": f"موافقات التأمين {low_ins['insurance_approval_pct']}% فقط في {ar_b(low_ins['branch'])}، مقابل {best_ins['insurance_approval_pct']}% في {ar_b(best_ins['branch'])}.",
            "en": f"Insurance approval is only {low_ins['insurance_approval_pct']}% in {low_ins['branch']}, against {best_ins['insurance_approval_pct']}% in {best_ins['branch']}.",
        },
        "spend": {
            "ar": f"إنفاق المريض في أبها نحو نصف بقية الفروع: {b.set_index('branch').loc['Abha', 'spend_per_patient']:.2f} ريال.",
            "en": f"Spend per patient in Abha is SAR {b.set_index('branch').loc['Abha', 'spend_per_patient']:.2f}, about half the other branches.",
        },
        "map": {
            "ar": f"{big3:.0f}% من المرضى في الرياض وجدة والخبر. اختر فرعًا لعرض عياداته.",
            "en": f"{big3:.0f}% of patients are in Riyadh, Jeddah and Khobar. Pick a branch to see its clinics.",
        },
    }


def branch_shares(t: dict, branch: str) -> dict:
    """The branch's share of the hospital's patients, spend and complaints in 2025, in percent."""
    b = t["branches"]
    row = b.set_index("branch").loc[branch]
    return {
        "patients": row["patients_2025"] / b["patients_2025"].sum() * 100,
        "spend": row["spend_sar"] / b["spend_sar"].sum() * 100,
        "complaints": row["complaints_2025"] / b["complaints_2025"].sum() * 100,
    }


def _share_insight(t: dict, branch: str) -> dict:
    sh = {k: round(v) for k, v in branch_shares(t, branch).items()}
    p, s, c = sh["patients"], sh["spend"], sh["complaints"]
    ar = C.BRANCHES_AR[branch]

    def cmp(v):
        return ("أكبر", "larger") if v > p else ("أصغر", "smaller") if v < p else ("قريب", "close")

    (s_ar, s_en), (c_ar, c_en) = cmp(s), cmp(c)
    if s_en == c_en and s_en != "close":
        return {
            "ar": f"نصيب {ar} من الإنفاق ({s}%) ومن الشكاوى ({c}%) {s_ar} من نصيبها من المرضى ({p}%).",
            "en": f"{branch}'s share of spend ({s}%) and of complaints ({c}%) is {s_en} than its share of patients ({p}%).",
        }
    s_ar_full = "قريب من" if s_en == "close" else f"{s_ar} من"
    s_en_full = "close to" if s_en == "close" else f"{s_en} than"
    c_ar_full = "قريب منه" if c_en == "close" else c_ar
    c_en_full = "close to it" if c_en == "close" else c_en
    return {
        "ar": f"نصيب {ar} من الإنفاق ({s}%) {s_ar_full} نصيبها من المرضى ({p}%)، ونصيبها من الشكاوى ({c}%) {c_ar_full}.",
        "en": f"{branch}'s share of spend ({s}%) is {s_en_full} its share of patients ({p}%); "
              f"its share of complaints ({c}%) is {c_en_full}.",
    }


def branch_insights(t: dict, branch: str) -> dict:
    b = t["branches"].set_index("branch").loc[branch]
    bc = t["branch_clinic"][t["branch_clinic"]["branch"] == branch]
    m = t["monthly"][t["monthly"]["branch"] == branch]
    ar = C.BRANCHES_AR[branch]
    big = bc.loc[bc["patients"].idxmax()]
    big_share = big["patients"] / bc["patients"].sum() * 100
    pub = bc[bc["published"]]
    worst = pub.loc[pub["rate"].idxmax()]
    withheld = bc[~bc["published"]]
    y25 = m[m["year"] == 2025]
    peak = y25.loc[y25["patients"].idxmax()]
    change = b["patients_change_pct"]
    if len(withheld):
        names_ar = " و".join(withheld["clinic_ar"])
        names_en = ", ".join(withheld["clinic"])
        held_ar = f" وحُجب معدل {names_ar} لصغر العينة." if len(withheld) == 1 else f" وحُجبت معدلات {names_ar} لصغر العينة."
        held_en = f" {names_en} withheld (too few cases)."
    else:
        held_ar = held_en = ""
    direction_ar = "ارتفع" if change > 0 else "انخفض"
    direction_en = "up" if change > 0 else "down"
    return {
        "share": _share_insight(t, branch),
        "clinics": {
            "ar": f"{big['clinic_ar']} أكبر عيادات {ar}، وفيها {big_share:.0f}% من مرضى الفرع.",
            "en": f"{big['clinic']} is {branch}'s largest clinic, with {big_share:.0f}% of the branch's patients.",
        },
        "rates": {
            "ar": f"أعلى معدل شكاوى في {worst['clinic_ar']}: {worst['rate']:.1f} لكل ألف مريض.{held_ar}",
            "en": f"Highest complaint rate: {worst['clinic']}, {worst['rate']:.1f} per 1,000 patients.{held_en}",
        },
        "trend": {
            "ar": f"ذروة الفرع في {MONTHS_AR[int(peak['month']) - 1]}، و{direction_ar} عدد مرضاه في 2025 بنسبة {abs(change):.1f}% عن 2024.",
            "en": f"The branch peaks in {MONTHS_EN_LONG[int(peak['month']) - 1]}; 2025 patients are {direction_en} {abs(change):.1f}% on 2024.",
        },
    }
