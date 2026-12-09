<p align="center">
  <img src="assets/banner.png" alt="First Care Hospital: branch, clinic and patient analytics" width="100%">
</p>

# First Care Hospital: Branch and Clinic Analytics Dashboard



---

## About the project

**First Care Hospital** runs four branches in **Riyadh, Jeddah, Khobar and Abha**. This project turns the
hospital's records on patients, spend, insurance approvals, satisfaction, clinics and complaints into an
interactive bilingual dashboard, a self-contained analysis notebook and 18 figures.

This project was developed as the final practical deliverable for the Data Visualization & Storytelling Course at **[@SDAIAAcademy](https://github.com/SDAIAAcademy)**.

---

## Live dashboard

**Open it here:** https://first-care-hospital.vercel.app

### Dashboard preview

**Overview: headline figures for all four branches**

![Dashboard overview](assets/dashboard-overview.png)

**Map of the Kingdom: choose a branch to open its clinics**

![Branch map](assets/dashboard-map.png)

**Branch view: the specialty clinics of one branch (Jeddah)**

![Branch view](assets/dashboard-branch.png)

---

## Key outputs and deliverables

### Interactive executive dashboard

- **Bilingual:** Arabic (right to left) by default, English (left to right) with one click. Add `?lang=en`
  to the address to open it in English.
- **Overview first:** six headline indicators with icons, then the map and the branch list, followed by
  four analytical charts for all branches.
- **Map of Saudi Arabia:** each branch is a circle sized by its patients. Clicking a branch, on the map or in
  the list, opens its **specialty clinics**: Orthopedic, Dental, Physiotherapy, Surgery and Emergency.
- **Branch view:** six branch indicators compared with the hospital average, five clinic cards, patients
  and complaint rates by clinic, and the branch's monthly pattern for 2023 to 2025. Tabs switch between
  branches.
- **A one-line analysis under every chart**, written from the data itself, in both languages.
- **Live clock:** Riyadh time, with the Gregorian date and the Hijri (Umm al-Qura) date.
- **Dark theme with motion:**
  - the card borders carry a moving blue-to-green light;
  - bars grow, lines draw themselves, rings fill and numbers count up when a card scrolls into view;
  - the branch circles on the map pulse.
  - Everything stops for visitors who ask their system for reduced motion.
- **Readable for everyone:**
  - every chart has hover tooltips;
  - a table button flips any chart into its data table;
  - keyboard navigation works on the map and the branch list;
  - the layout adapts to phones.
- **No libraries:** plain HTML, CSS and JavaScript, built from the same numbers as the notebook, so the
  dashboard and the notebook always agree.

### Executive KPIs (2025)

| Indicator | Value |
|---|---|
| Patients | **73,079** (-0.4% against 2024) |
| Patient spend | **SAR 1.24 million**, or SAR 16.97 per patient |
| Patient satisfaction (weighted by patients) | **3.72 / 5** (+0.10 against 2024) |
| Insurance approval (weighted by patients) | **81.0%** |
| Complaints | **1,450**, or 19.8 per 1,000 patients |
| Network | **4 branches**, with **5 specialty clinics** in each |

### Branch summary (2025)

| Branch | Patients | Share | Spend (SAR) | Spend per patient | Insurance approval | Satisfaction | Complaints per 1,000 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Riyadh | 27,350 | 37.4% | 500,000 | 18.28 | 90% | 3.1 | 21.9 |
| Jeddah | 19,819 | 27.1% | 350,000 | 17.66 | 75% | 3.9 | 21.9 |
| Khobar | 18,422 | 25.2% | 320,000 | 17.37 | 95% | 4.2 | 16.5 |
| Abha | 7,488 | 10.2% | 70,000 | 9.35 | 30% | 4.3 | 15.1 |

### The analysis questions, answered

| Question | Answer |
|---|---|
| Who visits the most? | Riyadh: 27,350 patients (37.4% of the hospital). |
| Who spends the most? | Riyadh: SAR 500,000. Its spend per patient is also the highest (SAR 18.28). |
| Who has the highest satisfaction? | Abha: 4.3 / 5. |
| Who has the most insurance approval? | Khobar: 95%. |
| Do more patients relate to higher spending? | Yes: r = 1.00 across the 4 branches. |
| Does spending relate to satisfaction? | Inversely: r = -0.84. Busier, higher-spend branches score lower. With 4 points this is a pattern, not proof. |

---

## Analysis and figures

All figures are in [`figures/`](figures) and are rebuilt by running the notebook `first_care_hospital.ipynb`. They share the dashboard's
dark theme and colour rules:

- each branch keeps one colour wherever bars sit side by side;
- scatter plots and the map use one colour with direct labels;
- magnitude uses a single blue scale, and correlation uses blue to red with a grey middle.

The branch colours passed a colour-vision-deficiency check against the dark background.

### 1. Four branches at a glance

![Branch overview](figures/01_branch_overview.png)

Four measures side by side, one panel each, so no measure needs a second axis.
- Riyadh leads on volume (27,350 patients) and spend (SAR 500,000).
- Abha has the highest satisfaction (4.3) but by far the lowest insurance approval (30%).
- Khobar combines high approval (95%) with good satisfaction (4.2).

### 2. More patients, more spend

![Patients against spend](figures/02_patients_vs_spend.png)

Spend rises almost in step with patient volume (r = 1.00).

With only four branches, a correlation describes these four points; it does not prove that one causes the
other. Abha sits low on both measures.

### 3. How the branch measures move together

![Correlation heatmap](figures/03_correlation_heatmap.png)

**Red means the measures move together; blue means they move apart.**
- Satisfaction falls as volume and spend rise (r = -0.86 and -0.84). The largest branches have the least
  satisfied patients.
- Insurance approval moves with volume (r = 0.86).

### 4. Data-quality check

![Data quality](figures/04_data_quality.png)

The notebook plants four typical problems in a copy of the branch table:
- a missing spend value;
- a placeholder patient count of `999`;
- an unknown branch name (`GCC`);
- a duplicate row.

Profiling finds all four, and cleaning fixes them. The duplicate is dropped; the other three are restored
through the record key. After cleaning, the table matches the reference exactly. The placeholder alone
pulled the average branch size from 18,270 down to 16,648.

### 5. Monthly patients by year

![Monthly patients by year](figures/05_monthly_patients_by_year.png)

The hospital has a strong summer peak every July (about 8,700 patients against about 4,300 in January).
Three months break the pattern: **October 2024 (+26%)**, **February 2025 (+14%)** and **October 2025
(+25%)** above expected.

### 6. Seasonal index

![Seasonal index](figures/06_seasonal_index.png)

Each month of the 2023 base year is divided by the average month. **July runs 48% above average; January
runs 27% below.** May to August are the months to staff up for.

### 7. Actual against expected patients

![Actual against expected](figures/07_actual_vs_expected.png)

`Expected` spreads each year's total over the months by the seasonal pattern. Only the three surge months
cross the 10% threshold; every other month tracks the expected line closely. The method separates true
surges from normal seasonality.

### 8. Monthly patients by branch

![Monthly patients by branch](figures/08_monthly_by_branch.png)

Each panel has its own scale (free scales), so the shape of every branch is visible:
- Khobar swings the most between winter and summer.
- Abha is the flattest and peaks in October.

On a shared scale, Abha would look like a flat line.

### 9. Patient satisfaction, 2024 and 2025

![Satisfaction](figures/09_satisfaction_2024_2025.png)

Every branch gained 0.1 points. The hospital figure is **weighted by patients**, so Riyadh, the largest
branch with the lowest score, pulls it down to 3.72. A simple average of the four branches would give an
inflated 3.88.

### 10. Clinics ranked by complaints: count against rate

![Complaints count against rate](figures/10_complaints_count_vs_rate.png)

**Counts favour large clinics; rates per 1,000 patients compare clinics fairly.**
- Emergency leads on both: 800 complaints, or 30.1 per 1,000 patients.
- Dental is third by count but second by rate (27.8).
- Orthopedic is busy but rarely complained about (5.7).

### 11. Complaint rate and clinic size

![Complaint rate bubble chart](figures/11_complaint_rate_bubble.png)

**The bubble size shows patients.** Emergency is both the busiest clinic and the one with the highest
complaint rate, which makes it the first place to act. Orthopedic shows that volume alone does not produce
complaints.

### 12. Complaints per 1,000 patients, by branch and clinic

![Branch by clinic rates](figures/12_branch_clinic_rates.png)

**A rate is published only with at least 10 complaints and 1,000 patients.** Otherwise one or two
complaints would swing it. Four cells are withheld: Abha Orthopedic, Abha Physiotherapy, Abha Surgery
and Khobar Surgery.

The hot spots are **Jeddah Dental (47.4)** and **Riyadh Emergency (44.5)**.

### 13. Daily clinic load, 2025 (simulated)

![Daily clinic load](figures/13_clinic_load.png)

1,825 clinic-days, drawn with transparency so that dense areas show up.
- Busier days fill the clinics.
- The link is clearer on weekly totals (r = 0.96) than on single clinic-days (r = 0.83). Aggregation
  removes day-to-day noise.

### 14. One large bill doubles the mean

![Mean against median](figures/14_bill_mean_vs_median.png)

Five sample bills: one SAR 6,000 bill lifts the mean to SAR 2,000, twice the median of SAR 1,000. **Report
medians for skewed money data.**

### 15. Same data, two stories

![Misleading against honest axis](figures/15_misleading_vs_honest_axis.png)

Hospital satisfaction rose from 3.52 to 3.62 to 3.72. On an axis that starts at 3.49, the 2025 bar looks
almost eight times taller than 2023. On an honest axis that starts at zero, it is a small, steady gain. **Bar
charts must start at zero.**

### 16. A running total hides a flat year

![Running total](figures/16_running_total_vs_yearly.png)

A running total can only climb (68,663, then 142,063, then 215,142), so it hides what happened each year.
Patients grew 6.9% in 2024 and slipped 0.4% in 2025.

### 17 and 18. Patients by branch and year, in English and Arabic

![Patients by branch and year](figures/17_patients_by_branch_year.png)
![Patients by branch and year, Arabic](figures/18_patients_by_branch_year_ar.png)

- **Jeddah is the only branch that grew in 2025 (+7.7%).** Riyadh stays the largest in all three years.
- Each line has its own marker shape as well as its colour, so the chart also works in print and for
  colour-blind readers.
- The Arabic version uses `arabic-reshaper` and `python-bidi`, because Matplotlib does not join Arabic
  letters or order them right to left. Its y-axis sits on the right.

---

## Author

**[@AsimMasmali](https://github.com/AsimMasmali)**
