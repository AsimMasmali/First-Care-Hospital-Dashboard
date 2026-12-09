"""Static figures for the README (dark theme matching the dashboard).

Colour rules (validated with a CVD check on the dark surface):
* branches keep one colour each, in a fixed order, wherever bars are adjacent;
* scatter and map marks use one colour plus direct labels;
* magnitude uses one blue ramp; correlation uses blue <-> red with a grey middle.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

from . import analysis as A  # noqa: E402
from . import config as C  # noqa: E402
from .quality import clean, make_dirty, profile  # noqa: E402

# ---------------------------------------------------------------------------
# Theme
# ---------------------------------------------------------------------------
BG = "#071226"
PANEL = "#0C1C3A"
GRID = "#1C2E52"
TEXT = "#EAF1FF"
MUTED = "#93A6CC"
ACCENT = "#47CD89"   # brand green: highlights only
BLUE = "#338CED"     # single-series default
RED = "#EB6263"
ALERT = "#F18A59"    # flagged months
BRANCH_COLORS = {"Riyadh": "#338CED", "Jeddah": "#E76624", "Khobar": "#9887EF", "Abha": "#00A888"}
YEAR_COLORS = {2023: "#2F5A9E", 2024: "#5E8FD6", 2025: "#47CD89"}
SEQUENTIAL = LinearSegmentedColormap.from_list("blue", ["#14305E", "#1757AC", "#338CED", "#9CCBFF"])
DIVERGING = LinearSegmentedColormap.from_list("div", [BLUE, "#3A4458", RED])
SOURCE = "Source: First Care Hospital, fictional teaching data (2023-2025)."


def _font() -> str:
    for path in sorted((Path.home() / "Library" / "Fonts").glob("IBMPlexSansArabic-*.ttf")):
        font_manager.fontManager.addfont(str(path))
    names = {f.name for f in font_manager.fontManager.ttflist}
    return "IBM Plex Sans Arabic" if "IBM Plex Sans Arabic" in names else "DejaVu Sans"


def apply_theme() -> None:
    plt.rcParams.update({
        "font.family": _font(),
        "font.size": 10.5,
        "figure.facecolor": BG,
        "axes.facecolor": PANEL,
        "axes.edgecolor": GRID,
        "axes.labelcolor": MUTED,
        "axes.titlecolor": TEXT,
        "axes.titlesize": 12,
        "axes.titleweight": "semibold",
        "axes.titlelocation": "left",
        "axes.titlepad": 10,
        "axes.grid": True,
        "grid.color": GRID,
        "grid.linewidth": 0.8,
        "axes.axisbelow": True,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "text.color": TEXT,
        "legend.frameon": False,
        "legend.labelcolor": TEXT,
        "savefig.facecolor": BG,
        "savefig.dpi": 160,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.3,
    })


def _frame(fig, title: str, subtitle: str = "") -> None:
    """Lay the figure out, then add a title band of fixed height and a source line."""
    fig.tight_layout()
    h = fig.get_figheight()
    band = 1.0 if subtitle else 0.7
    if any(ax.get_title() for ax in fig.axes):
        band += 0.3  # room for the panel titles under the subtitle
    fig.subplots_adjust(top=1 - band / h)
    fig.text(0.012, 1 - 0.22 / h, title, ha="left", va="top", fontsize=15, fontweight="bold", color=TEXT)
    if subtitle:
        fig.text(0.012, 1 - 0.56 / h, subtitle, ha="left", va="top", fontsize=10.5, color=MUTED)
    fig.text(0.012, -0.08 / h, SOURCE, ha="left", va="top", fontsize=8.5, color=MUTED)


def _thousands(ax, axis="x"):
    f = matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:,.0f}")
    (ax.xaxis if axis == "x" else ax.yaxis).set_major_formatter(f)


def _save(fig, out: Path, name: str) -> Path:
    path = out / name
    fig.savefig(path)
    plt.close(fig)
    return path


# ---------------------------------------------------------------------------
# Figures
# ---------------------------------------------------------------------------
def branch_overview(t, out):
    b = t["branches"]
    panels = [
        ("patients_2025", "Patients, 2025", "{:,.0f}"),
        ("spend_sar", "Patient spend (SAR)", "{:,.0f}"),
        ("satisfaction_2025", "Satisfaction (out of 5)", "{:.1f}"),
        ("insurance_approval_pct", "Insurance approval (%)", "{:.0f}%"),
    ]
    fig, axes = plt.subplots(2, 2, figsize=(12, 6.4))
    colors = [BRANCH_COLORS[x] for x in b["branch"]]
    for ax, (col, title, f) in zip(axes.flat, panels):
        bars = ax.barh(b["branch"], b[col], color=colors, height=0.62, edgecolor=PANEL, linewidth=2)
        ax.invert_yaxis()
        ax.set_title(title)
        ax.bar_label(bars, labels=[f.format(v) for v in b[col]], padding=5, color=TEXT, fontsize=10)
        ax.set_xlim(0, b[col].max() * 1.22)
        ax.grid(axis="y", visible=False)
        ax.tick_params(axis="y", length=0, labelcolor=TEXT)
        if col in ("patients_2025", "spend_sar"):
            _thousands(ax)
    _frame(fig, "Four branches at a glance",
           "Riyadh leads on volume and spend; Abha scores highest on satisfaction but lowest on insurance approval.")
    return _save(fig, out, "01_branch_overview.png")


def patients_vs_spend(t, out):
    b = t["branches"]
    r = A.correlations(b).loc["patients_2025", "spend_sar"]
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.scatter(b["patients_2025"], b["spend_sar"], s=140, color=BLUE, edgecolor=PANEL, linewidth=2, zorder=3)
    for _, row in b.iterrows():
        ax.annotate(row["branch"], (row["patients_2025"], row["spend_sar"]), xytext=(10, -4),
                    textcoords="offset points", color=TEXT, fontsize=10.5)
    ax.set_xlabel("Patients, 2025")
    ax.set_ylabel("Patient spend (SAR)")
    ax.set_xlim(0, b["patients_2025"].max() * 1.15)
    ax.set_ylim(0, b["spend_sar"].max() * 1.15)
    _thousands(ax, "x"); _thousands(ax, "y")
    ax.text(0.03, 0.92, f"r = {r:.2f}  (n = 4 branches)", transform=ax.transAxes, color=ACCENT, fontsize=11)
    _frame(fig, "More patients, more spend",
           "Spend rises almost in step with volume; with four points this is a pattern, not proof.")
    return _save(fig, out, "02_patients_vs_spend.png")


def correlation_heatmap(t, out):
    corr = A.correlations(t["branches"])
    labels = ["Patients", "Spend", "Satisfaction", "Insurance approval"]
    fig, ax = plt.subplots(figsize=(7.6, 6))
    im = ax.imshow(corr.values, cmap=DIVERGING, vmin=-1, vmax=1)
    ax.set_xticks(range(4), labels, rotation=20, ha="right")
    ax.set_yticks(range(4), labels)
    ax.grid(False)
    for i in range(4):
        for j in range(4):
            ax.text(j, i, f"{corr.values[i, j]:.2f}", ha="center", va="center", color=TEXT, fontsize=11)
    cb = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cb.outline.set_visible(False)
    cb.ax.tick_params(colors=MUTED)
    _frame(fig, "How the branch measures move together",
           "Satisfaction falls as volume and spend rise (r = -0.86 and -0.84).")
    return _save(fig, out, "03_correlation_heatmap.png")


def data_quality(t, out):
    raw = make_dirty(t["branches"])
    cleaned, _ = clean(raw, t["branches"])
    before, after = profile(raw), profile(cleaned)
    keys = ["duplicate_rows", "missing_values", "invalid_patients", "unknown_branches"]
    labels = ["Duplicate rows", "Missing values", "Placeholder counts (999)", "Unknown branch names"]
    y = np.arange(len(keys))
    fig, ax = plt.subplots(figsize=(9.5, 4.4))
    ax.barh(y - 0.18, [before[k] for k in keys], height=0.34, color=ALERT, label="Before cleaning")
    ax.barh(y + 0.18, [after[k] for k in keys], height=0.34, color=ACCENT, label="After cleaning")
    for i, k in enumerate(keys):
        ax.text(before[k] + 0.04, i - 0.18, str(before[k]), va="center", color=TEXT)
        ax.text(after[k] + 0.04, i + 0.18, str(after[k]), va="center", color=TEXT)
    ax.set_yticks(y, labels)
    ax.invert_yaxis()
    ax.set_xlim(0, 1.6)
    ax.set_xticks([0, 1])
    ax.tick_params(axis="y", length=0, labelcolor=TEXT)
    ax.grid(axis="y", visible=False)
    ax.legend(loc="lower right")
    _frame(fig, "Data-quality check",
           f"{before['rows']} rows with 4 planted problems become {after['rows']} clean rows, matched back by record key.")
    return _save(fig, out, "04_data_quality.png")


def monthly_by_year(t, out):
    hm = t["hospital_monthly"]
    fig, ax = plt.subplots(figsize=(12, 5))
    ends = []
    for y, g in hm.groupby("year"):
        ax.plot(A.MONTHS_EN, g["patients"], color=YEAR_COLORS[y], linewidth=2.2, marker="o", markersize=5)
        ends.append([g["patients"].iloc[-1], y])
    ends.sort()
    gap = hm["patients"].max() * 0.07
    for i in range(1, len(ends)):
        ends[i][0] = max(ends[i][0], ends[i - 1][0] + gap)
    for yv, y in ends:
        ax.text(11.3, yv, str(y), color=YEAR_COLORS[y], va="center", fontsize=10.5, fontweight="semibold")
    for _, r in hm[hm["flagged"]].iterrows():
        dx = {2024: -42, 2025: 42}.get(r["year"], 0) if r["month"] == 10 else 0
        ax.annotate(f"{r['year']}: +{r['excess_pct']:.0f}%", (r["month"] - 1, r["patients"]), xytext=(dx, 12),
                    textcoords="offset points", ha="center", color=ALERT, fontsize=9.5)
    ax.set_ylabel("Patients per month")
    ax.set_ylim(0, hm["patients"].max() * 1.18)
    ax.set_xlim(-0.4, 12.0)
    _thousands(ax, "y")
    _frame(fig, "Monthly patients by year",
           "A summer peak every July; surges in Oct 2024, Feb 2025 and Oct 2025 stand out above the seasonal curve.")
    return _save(fig, out, "05_monthly_patients_by_year.png")


def seasonal_index(t, out):
    hm = t["hospital_monthly"]
    s = hm[hm["year"] == 2023]
    colors = [BLUE if v >= 1 else "#3A5A8C" for v in s["seasonal_index"]]
    fig, ax = plt.subplots(figsize=(12, 4.4))
    bars = ax.bar(A.MONTHS_EN, s["seasonal_index"], color=colors, width=0.7, edgecolor=PANEL, linewidth=2)
    ax.bar_label(bars, fmt="%.2f", padding=3, color=TEXT, fontsize=9.5)
    ax.axhline(1, color=ACCENT, linestyle="--", linewidth=1.4)
    ax.text(11.45, 1.02, "average", color=ACCENT, fontsize=9.5, ha="right", va="bottom")
    ax.set_ylim(0, 1.7)
    ax.set_ylabel("Seasonal index (1 = average month)")
    ax.grid(axis="x", visible=False)
    _frame(fig, "Seasonal index (2023 base year)",
           "July runs 48% above an average month; January runs 27% below.")
    return _save(fig, out, "06_seasonal_index.png")


def actual_vs_expected(t, out):
    hm = t["hospital_monthly"]
    fig, ax = plt.subplots(figsize=(14, 5))
    ax.plot(hm["date"], hm["expected"], color=MUTED, linestyle="--", linewidth=1.6, label="Expected (seasonal pattern)")
    ax.plot(hm["date"], hm["patients"], color=BLUE, linewidth=2.2, marker="o", markersize=4, label="Actual patients")
    hi = hm[hm["flagged"]]
    ax.scatter(hi["date"], hi["patients"], s=110, color=ALERT, edgecolor=PANEL, linewidth=2, zorder=5,
               label=f"More than {C.EXCESS_THRESHOLD_PCT}% above expected")
    for _, r in hi.iterrows():
        ax.annotate(f"+{r['excess_pct']:.0f}%", (r["date"], r["patients"]), xytext=(0, 12),
                    textcoords="offset points", ha="center", color=TEXT, fontsize=10)
    ax.set_ylim(0, hm["patients"].max() * 1.22)
    ax.set_ylabel("Patients per month")
    _thousands(ax, "y")
    ax.xaxis.set_major_formatter(matplotlib.dates.DateFormatter("%b\n%Y"))
    ax.xaxis.set_major_locator(matplotlib.dates.MonthLocator(bymonth=[1, 4, 7, 10]))
    ax.legend(loc="upper left", ncol=3)
    _frame(fig, "Actual against expected patients",
           "Only the three surge months break the 10% threshold; the rest track the seasonal pattern.")
    return _save(fig, out, "07_actual_vs_expected.png")


def monthly_by_branch(t, out):
    m = t["monthly"]
    y25 = m[m["year"] == 2025]
    fig, axes = plt.subplots(1, 4, figsize=(16, 4.2))
    for ax, b in zip(axes, C.BRANCHES):
        g = y25[y25["branch"] == b]
        ax.plot(A.MONTHS_EN, g["patients"], color=BRANCH_COLORS[b], linewidth=2.2)
        ax.fill_between(A.MONTHS_EN, g["patients"], color=BRANCH_COLORS[b], alpha=0.12)
        ax.set_title(f"{b}  ({g['patients'].sum():,} patients)")
        ax.set_ylim(0, g["patients"].max() * 1.2)
        ax.set_xticks([0, 6, 11], ["Jan", "Jul", "Dec"])
        _thousands(ax, "y")
    _frame(fig, "Monthly patients by branch, 2025 (each panel on its own scale)",
           "Khobar swings the most between winter and summer; Abha is the flattest and peaks in October.")
    return _save(fig, out, "08_monthly_by_branch.png")


def satisfaction_years(t, out):
    b = t["branches"]
    k = A.kpis(t)
    names = list(b["branch"]) + ["Overall"]
    v24 = list(b["satisfaction_2024"]) + [k["satisfaction_2024"]]
    v25 = list(b["satisfaction_2025"]) + [k["satisfaction_2025"]]
    x = np.arange(len(names))
    fig, ax = plt.subplots(figsize=(11, 4.8))
    b1 = ax.bar(x - 0.19, v24, width=0.36, color=YEAR_COLORS[2024], label="2024", edgecolor=PANEL, linewidth=2)
    b2 = ax.bar(x + 0.19, v25, width=0.36, color=YEAR_COLORS[2025], label="2025", edgecolor=PANEL, linewidth=2)
    ax.bar_label(b1, fmt="%.2f", padding=3, color=MUTED, fontsize=9)
    ax.bar_label(b2, fmt="%.2f", padding=3, color=TEXT, fontsize=9)
    ax.set_xticks(x, names)
    ax.set_ylim(0, 5.2)
    ax.set_ylabel("Average satisfaction (out of 5)")
    ax.grid(axis="x", visible=False)
    ax.legend(loc="upper left", ncol=2)
    _frame(fig, "Patient satisfaction, 2024 and 2025",
           "Every branch gained 0.1; 'Overall' is weighted by patients, so Riyadh pulls it down to 3.72.")
    return _save(fig, out, "09_satisfaction_2024_2025.png")


def complaints_count_vs_rate(t, out):
    c = t["clinics"]
    by_count = c.sort_values("complaints", ascending=False)
    by_rate = c.sort_values("rate", ascending=False)
    fig, axes = plt.subplots(1, 2, figsize=(14, 4.6))
    for ax, d, col, title, f in [
        (axes[0], by_count, "complaints", "Complaint count", "{:,.0f}"),
        (axes[1], by_rate, "rate", f"Complaints per {C.RATE_BASE:,} patients", "{:.1f}"),
    ]:
        colors = [ACCENT if i == 0 else BLUE for i in range(len(d))]
        bars = ax.barh(d["clinic"], d[col], color=colors, height=0.62, edgecolor=PANEL, linewidth=2)
        ax.invert_yaxis()
        ax.bar_label(bars, labels=[f.format(v) for v in d[col]], padding=5, color=TEXT)
        ax.set_xlim(0, d[col].max() * 1.2)
        ax.set_title(title)
        ax.grid(axis="y", visible=False)
        ax.tick_params(axis="y", length=0, labelcolor=TEXT)
    _frame(fig, "Clinics ranked by complaints: count against rate",
           "Dental is third by count but second by rate once patient volume is taken into account.")
    return _save(fig, out, "10_complaints_count_vs_rate.png")


def complaint_rate_bubble(t, out):
    c = t["clinics"].sort_values("rate", ascending=False)
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.hlines(c["clinic"], 0, c["rate"], color=GRID, linewidth=2)
    ax.scatter(c["rate"], c["clinic"], s=c["patients"] / 25, color=BLUE, alpha=0.55, edgecolor=BLUE, linewidth=1.5)
    for _, r in c.iterrows():
        ax.annotate(f"{r['rate']:.1f}  ({r['patients']:,} patients)", (r["rate"], r["clinic"]),
                    xytext=(np.sqrt(r["patients"] / 25) / 2 + 8, 0), textcoords="offset points",
                    va="center", color=TEXT)
    ax.invert_yaxis()
    ax.set_xlim(0, c["rate"].max() * 1.45)
    ax.set_xlabel(f"Complaints per {C.RATE_BASE:,} patients, 2025 (bubble size = patients)")
    ax.tick_params(axis="y", length=0, labelcolor=TEXT)
    ax.grid(axis="y", visible=False)
    _frame(fig, "Complaint rate and clinic size",
           "Emergency is both the busiest clinic and the one with the highest complaint rate.")
    return _save(fig, out, "11_complaint_rate_bubble.png")


def branch_clinic_heatmap(t, out):
    bc = t["branch_clinic"]
    rate = bc.pivot(index="branch", columns="clinic", values="published_rate").reindex(index=C.BRANCHES, columns=C.CLINICS)
    pts = bc.pivot(index="branch", columns="clinic", values="patients").reindex(index=C.BRANCHES, columns=C.CLINICS)
    cmp = bc.pivot(index="branch", columns="clinic", values="complaints").reindex(index=C.BRANCHES, columns=C.CLINICS)
    fig, ax = plt.subplots(figsize=(11.5, 5))
    im = ax.imshow(rate.values, cmap=SEQUENTIAL, vmin=0, vmax=np.nanmax(rate.values), aspect="auto")
    for i in range(rate.shape[0]):
        for j in range(rate.shape[1]):
            v = rate.values[i, j]
            if np.isnan(v):
                ax.add_patch(matplotlib.patches.Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor=PANEL,
                                                          hatch="///", edgecolor="#2A3F66", linewidth=0))
                ax.text(j, i, f"withheld\n{cmp.values[i, j]} complaints\n{pts.values[i, j]:,} patients",
                        ha="center", va="center", color=MUTED, fontsize=8.5, linespacing=1.4)
            else:
                ax.text(j, i, f"{v:.1f}", ha="center", va="center", color=TEXT if v < 30 else BG,
                        fontsize=11.5, fontweight="semibold")
    ax.set_xticks(range(len(C.CLINICS)), C.CLINICS)
    ax.set_yticks(range(len(C.BRANCHES)), C.BRANCHES)
    ax.grid(False)
    ax.tick_params(length=0, labelcolor=TEXT)
    cb = fig.colorbar(im, ax=ax, fraction=0.035, pad=0.03)
    cb.outline.set_visible(False)
    cb.ax.tick_params(colors=MUTED)
    _frame(fig, f"Complaints per {C.RATE_BASE:,} patients, by branch and clinic",
           f"Rates need at least {C.MIN_COMPLAINTS} complaints and {C.MIN_PATIENTS:,} patients to be published; "
           "Riyadh Emergency and Jeddah Dental stand out.")
    return _save(fig, out, "12_branch_clinic_rates.png")


def clinic_load(t, out):
    d = t["daily_clinic_load"]
    day = d.groupby("date")["demand"].sum().rename("patients")
    pts = d.merge(day, left_on="date", right_index=True)
    corr = A.load_correlations(d)
    fig, axes = plt.subplots(1, 2, figsize=(14, 4.8), gridspec_kw={"width_ratios": [2.2, 1]})
    axes[0].scatter(pts["patients"], pts["utilisation"] * 100, s=14, alpha=0.18, color=BLUE, linewidth=0)
    axes[0].set_xlabel("Hospital patients that day")
    axes[0].set_ylabel("Clinic utilisation (%)")
    axes[0].set_title(f"{len(pts):,} clinic-days, drawn with transparency")
    bars = axes[1].bar(["Clinic-day", "Weekly"], [corr["clinic_day"], corr["weekly"]],
                       color=[BLUE, ACCENT], width=0.55, edgecolor=PANEL, linewidth=2)
    axes[1].bar_label(bars, fmt="%.2f", padding=4, color=TEXT, fontsize=12)
    axes[1].set_ylim(0, 1.1)
    axes[1].set_title("Correlation with utilisation")
    axes[1].grid(axis="x", visible=False)
    _frame(fig, "Daily clinic load, 2025 (simulated)",
           "Busier days fill clinics; weekly totals show the link more clearly than single clinic-days.")
    return _save(fig, out, "13_clinic_load.png")


def bill_mean_median(t, out):
    s = A.bill_stats()
    bills = C.SAMPLE_BILLS_SAR
    fig, ax = plt.subplots(figsize=(9, 4.4))
    ax.bar([f"P{i}" for i in range(1, 6)], bills, color=BLUE, width=0.6, edgecolor=PANEL, linewidth=2)
    ax.axhline(s["mean"], color=ALERT, linewidth=1.6)
    ax.axhline(s["median"], color=ACCENT, linewidth=1.6)
    ax.text(-0.42, s["mean"] + 120, f"mean {s['mean']:,.0f}", color=ALERT, ha="left")
    ax.text(-0.42, s["median"] + 120, f"median {s['median']:,.0f}", color=ACCENT, ha="left")
    ax.set_ylabel("Bill (SAR)")
    _thousands(ax, "y")
    ax.grid(axis="x", visible=False)
    _frame(fig, "One large bill doubles the mean",
           "Five sample bills: the mean is twice the median, so report medians for skewed money data.")
    return _save(fig, out, "14_bill_mean_vs_median.png")


def misleading_axis(t, out):
    """Notebook cell 28: the same three numbers on a truncated and an honest axis."""
    hy = t["hospital_yearly"]
    years = hy["year"].astype(str).tolist()
    vals = hy["satisfaction"].tolist()
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.8))
    lo = min(vals) - C.MISLEADING_AXIS_PAD
    for ax, (ymin, ymax), title, color in [
        (axes[0], (lo, max(vals) + 0.03), "Misleading: the axis starts at {:.2f}".format(lo), ALERT),
        (axes[1], (0, C.SATISFACTION_MAX), "Honest: the axis starts at 0", ACCENT),
    ]:
        bars = ax.bar(years, vals, color=color, width=0.55, edgecolor=PANEL, linewidth=2)
        ax.bar_label(bars, fmt="%.2f", padding=3, color=TEXT)
        ax.set_ylim(ymin, ymax)
        ax.set_title(title)
        ax.set_ylabel("Average satisfaction (out of 5)")
        ax.grid(axis="x", visible=False)
    _frame(fig, "Same data, two stories",
           "A truncated axis makes a 0.2-point rise look like the score more than doubled; the honest axis shows a small gain.")
    return _save(fig, out, "15_misleading_vs_honest_axis.png")


def running_total(t, out):
    """Notebook cell 29: a running total always climbs, even when yearly patients do not."""
    hy = t["hospital_yearly"]
    years = hy["year"].astype(str).tolist()
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.8))
    for ax, col, title, color in [
        (axes[0], "running_total", "Running total since 2023", ALERT),
        (axes[1], "patients", "Patients in each year", ACCENT),
    ]:
        v = hy[col].tolist()
        ax.plot(years, v, color=color, linewidth=2.4, marker="o", markersize=8)
        for i, x in enumerate(v):
            ax.annotate(f"{x:,}", (i, x), xytext=(0, 12), textcoords="offset points", ha="center", color=TEXT)
        ax.set_ylim(0, max(v) * 1.22)
        ax.set_title(title)
        ax.set_ylabel("Patients")
        _thousands(ax, "y")
    _frame(fig, "A running total hides a flat year",
           "The cumulative line keeps rising, but yearly patients grew 6.9% in 2024 and slipped 0.4% in 2025.")
    return _save(fig, out, "16_running_total_vs_yearly.png")


MARKERS = {"Riyadh": "o", "Jeddah": "s", "Khobar": "^", "Abha": "D"}


def _ar(text: str) -> str:
    """Shape Arabic for matplotlib, which does not join letters or order right-to-left by itself."""
    try:
        import arabic_reshaper
        from bidi.algorithm import get_display
    except ImportError:  # optional dependency
        return text
    return get_display(arabic_reshaper.reshape(text))


def patients_by_branch_year(t, out, lang: str = "en"):
    """Notebook cell 30: patients by branch and year, in English or Arabic."""
    y = t["yearly"]
    arabic = lang == "ar"
    fig, ax = plt.subplots(figsize=(11, 4.8))
    years = [str(v) for v in C.YEARS]
    for b in C.BRANCHES:
        g = y[y["branch"] == b]
        vals = (g["patients"] / 1000).tolist()
        name = _ar(C.BRANCHES_AR[b]) if arabic else b
        ax.plot(years, vals, color=BRANCH_COLORS[b], marker=MARKERS[b], markersize=8, linewidth=2.2, label=name)
        nudge = {"Jeddah": 6, "Khobar": -6}.get(b, 0)  # keep the two close end labels apart
        ax.annotate(name, (2, vals[-1]), xytext=(12, nudge), textcoords="offset points", va="center", color=TEXT)
    ax.set_ylim(0, y["patients"].max() / 1000 * 1.2)
    ax.set_xlim(-0.2, 2.45)
    ax.set_xlabel(_ar("السنة") if arabic else "Year")
    ax.set_ylabel(_ar("المرضى (بالآلاف)") if arabic else "Patients (thousands)")
    if arabic:
        ax.yaxis.tick_right()
        ax.yaxis.set_label_position("right")
        ax.spines["left"].set_visible(False)
        ax.spines["right"].set_visible(True)
    ax.legend(loc="lower left" if not arabic else "lower right", ncol=4)
    if arabic:
        _frame(fig, _ar("المرضى حسب الفرع، 2023 إلى 2025"),
               _ar("جدة الفرع الوحيد الذي نما في 2025، والرياض الأكبر في السنوات الثلاث."))
        for txt in fig.texts:
            txt.set_ha("right")
            txt.set_x(0.988)
        fig.texts[-1].set_text(_ar("المصدر: مستشفى الرعاية الأولى، بيانات تعليمية افتراضية (2023 إلى 2025)."))
        return _save(fig, out, "18_patients_by_branch_year_ar.png")
    _frame(fig, "Patients by branch, 2023 to 2025",
           "Jeddah is the only branch that grew in 2025; Riyadh stays the largest in all three years.")
    return _save(fig, out, "17_patients_by_branch_year.png")


def patients_by_branch_year_ar(t, out):
    return patients_by_branch_year(t, out, "ar")


ALL = [branch_overview, patients_vs_spend, correlation_heatmap, data_quality, monthly_by_year,
       seasonal_index, actual_vs_expected, monthly_by_branch, satisfaction_years,
       complaints_count_vs_rate, complaint_rate_bubble, branch_clinic_heatmap, clinic_load, bill_mean_median,
       misleading_axis, running_total, patients_by_branch_year, patients_by_branch_year_ar]


def make_all(t: dict, out: Path) -> list[Path]:
    apply_theme()
    out.mkdir(parents=True, exist_ok=True)
    return [fn(t, out) for fn in ALL]
