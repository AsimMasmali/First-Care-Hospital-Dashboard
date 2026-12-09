"""Source-of-truth inputs for the First Care Hospital project.

Every hard-coded number in the project lives here, next to the notebook cell
it came from. Everything else (tables, charts, dashboard) is derived from
these values by ``fch.data``, so the whole project stays consistent.

The data set is fictional and was written for a data-analysis exercise.
"""

# ---------------------------------------------------------------------------
# Branches: the anchor table (original notebook, cell 1)
# ---------------------------------------------------------------------------
BRANCHES = ["Riyadh", "Jeddah", "Khobar", "Abha"]
BRANCHES_AR = {"Riyadh": "الرياض", "Jeddah": "جدة", "Khobar": "الخبر", "Abha": "أبها"}

PATIENTS_2025 = [27350, 19819, 18422, 7488]
SPEND_SAR = [500000, 350000, 320000, 70000]
INSURANCE_APPROVAL_PCT = [90, 75, 95, 30]
SATISFACTION_2025 = [3.1, 3.9, 4.2, 4.3]  # out of 5

# Previous year (cell 20). Its 2025 satisfaction scores contradicted the
# anchor table, so 2025 comes from the anchor and 2024 keeps the notebook's
# year-on-year change of +0.1 for every branch.
PATIENTS_2024 = [28000, 18400, 19000, 8000]
SATISFACTION_CHANGE_2024_TO_2025 = 0.1

# Branch locations (city centres), used by the dashboard map.
COORDS = {
    "Riyadh": (24.7136, 46.6753),
    "Jeddah": (21.4858, 39.1925),
    "Khobar": (26.2172, 50.1971),
    "Abha": (18.2164, 42.5053),
}

# ---------------------------------------------------------------------------
# Clinics (cell 14)
# ---------------------------------------------------------------------------
CLINICS = ["Orthopedic", "Dental", "Physiotherapy", "Surgery", "Emergency"]
CLINICS_AR = {
    "Orthopedic": "العظام",
    "Dental": "الأسنان",
    "Physiotherapy": "العلاج الطبيعي",
    "Surgery": "الجراحة",
    "Emergency": "الطوارئ",
}
CLINIC_COMPLAINTS_2025 = [100, 350, 150, 50, 800]

# The notebook reused the branch patient counts as clinic patient counts
# (they summed to 114,897 against 73,079 patients in the hospital). They are
# kept only as relative weights and rescaled to the hospital total.
CLINIC_PATIENT_WEIGHTS = [27350, 19819, 18422, 7488, 41818]

# Dental complaints by branch (cell 16) summed to 650 against 350 dental
# complaints in total. Kept as relative weights for the dental row.
DENTAL_COMPLAINT_WEIGHTS = [100, 350, 150, 50]

# ---------------------------------------------------------------------------
# Rates and publication rule (cells 15-17)
# ---------------------------------------------------------------------------
RATE_BASE = 1000          # complaints per 1,000 patients
MIN_COMPLAINTS = 10       # publish a rate only with at least 10 complaints
MIN_PATIENTS = 1000       # ... and at least 1,000 patients

# ---------------------------------------------------------------------------
# Monthly patients (cells 18, 19 and 25)
# ---------------------------------------------------------------------------
YEARS = [2023, 2024, 2025]
GROWTH_2023_TO_2024 = 0.069  # the notebook's expected annual growth

# Seasonal shape per branch (cell 25). Only the shape is used: the notebook's
# monthly figures were in tens of thousands per month, which cannot match the
# annual totals, so each year is rescaled to its annual total.
MONTHLY_SHAPE = {
    "Riyadh": [19000, 20000, 21000, 22000, 24000, 25000, 27000, 24000, 21000, 20000, 19000, 18000],
    "Jeddah": [25000, 28000, 30000, 32000, 35000, 44000, 50000, 47000, 35000, 30000, 28000, 26000],
    "Khobar": [6000, 7000, 9000, 11000, 15000, 21000, 24600, 20000, 12000, 9000, 7000, 6000],
    "Abha": [5000, 5200, 5500, 5800, 6000, 6300, 6800, 7000, 6800, 6500, 6700, 6900],
}

# Demand surges (cell 18, "festival_boost"): extra share of patients in a month.
SURGES = {"2024-10": 0.29, "2025-02": 0.18, "2025-10": 0.29}
EXCESS_THRESHOLD_PCT = 10  # flag a month more than 10% above expected

# ---------------------------------------------------------------------------
# Cells 28-30 (added later): yearly satisfaction, running total, patients by
# branch and year. Their hard-coded figures (about 250,000 patients a year,
# satisfaction jumping from 4.01 to 3.15 to 4.50) contradicted the anchor
# table, so the charts now read the yearly table built by fch.data.
# The misleading-axis demo keeps the notebook's idea: a y-axis that starts
# just under the smallest value.
# ---------------------------------------------------------------------------
MISLEADING_AXIS_PAD = 0.03   # the truncated axis starts 0.03 below the minimum
SATISFACTION_MAX = 5

# ---------------------------------------------------------------------------
# Simulation settings (cell 11) and the bill sample (cell 10)
# ---------------------------------------------------------------------------
SEED = 42
TARGET_UTILISATION = 0.85     # clinic capacity is sized for a busy-day load at 85%
UTILISATION_NOISE = 0.08
SAMPLE_BILLS_SAR = [500, 1000, 1000, 1500, 6000]
