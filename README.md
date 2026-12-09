<p align="center">
  <img src="assets/banner.png" alt="First Care Hospital: branch, clinic and patient analytics" width="100%">
</p>

# First Care Hospital: Branch and Clinic Analytics Dashboard



---

## About the project

**First Care Hospital** runs four branches in **Riyadh, Jeddah, Khobar and Abha**. This project turns the
hospital's records on patients, spend, insurance approvals, satisfaction, clinics and complaints into:

This project was developed as the final practical deliverable for the Data Visualization & Storytelling Course at **[@SDAIAAcademy](https://github.com/SDAIAAcademy)**
.

---

## Live dashboard

**Open it here:** https://asimmasmali.github.io/first-care-hospital/

You can also open `dashboard/index.html` in any browser. It needs no server and no installation.

### Dashboard preview

**Overview: headline figures for all four branches**

![Dashboard overview](assets/dashboard-overview.png)

**Map of the Kingdom: choose a branch to open its clinics**

![Branch map](assets/dashboard-map.png)

**Branch view: the specialty clinics of one branch (Jeddah)**

![Branch view](assets/dashboard-branch.png)

---

## Key outputs and deliverables

### Interactive executive dashboard (`dashboard/index.html`)

- **Bilingual:** Arabic (right to left) by default, English (left to right) with one click. Add `?lang=en`
  to the address to open it in English.
- **Overview first:** six headline indicators with icons, then six analytical charts for all branches.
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
- **No libraries:** plain HTML, CSS and JavaScript. `build.py` generates `data.js` from the Python
  pipeline, so the dashboard and the notebook always show the same numbers.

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

All figures are in [`figures/`](figures) and are rebuilt by `python build.py`. They share the dashboard's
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
- Orthopedic is busy but rarely complained about (5.8).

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

## Data cleaning and consistency

The original exercise notebook (kept unchanged in
[`notebooks/original/`](notebooks/original/First_care_Hospital.ipynb)) had numbers that contradicted each
other, and code left over from an earlier hotel exercise.

**Rule applied:** the branch table in cell 1 and the clinic complaint counts in cell 14 are the reference.
Every other figure was rescaled to agree with them, and every change is listed below. Cell numbers count
from 1.

| Cell | Problem found | Fix |
|---|---|---|
| 1 | Column names mixed styles (`origin`, `number_patients_2025`, `Percentage_Insurance_approval`). | Values kept as they are; columns renamed to `branch`, `patients_2025`, `insurance_approval_pct` and so on. |
| 3-4 | A correlation of four points was presented without a caveat; one generic chart per metric. | Kept the comparison table and the correlations, with the caveat stated; replaced the charts with a four-panel overview. |
| 5 | Hotel leftovers (`stay_id`). | Kept as a data-quality exercise with a record key; detection and cleaning are separate, tested functions. |
| 6 | The missing-value groups were mislabelled. "Day Patients" filtered on 0 patients and returned `NaN`; "overall" covered only rows with patients. | Replaced with a profile that counts missing values, placeholders, unknown names and duplicates. |
| 7 | Chart label "Mean Nights" (hotel). | Relabelled; the placeholder `999` is now recovered through the record key. |
| 8 | The histogram of `[1]*27350 + [2]*19819 ...` measured nothing. | Removed; the branch overview shows the same counts properly. |
| 9 | "Tilal - Length of Stay (Nights)": hotel data. | Removed. |
| 10 | The sample of five bills. | Kept as the mean-against-median lesson. |
| 11 | The simulation used "Sales" and "Price_range" for 4 clinics, with 50-1,000 random patients a day (about 190,000 a year against 73,079). | Rebuilt for 5 clinics in 2025: daily patients add up to the monthly totals, and the weekend is quieter. |
| 13 | The variable `hotel_corr`. | Renamed; compares clinic-day and weekly correlation. |
| 14 | Clinic patients were copied from branch patients: 114,897 in total against 73,079. | Kept as proportions and rescaled to the hospital total. |
| 16 | Dental complaints by branch added up to 650 against 350 in total. | Kept as proportions and rescaled to 350; every clinic now has a branch breakdown. |
| 17 | The publication rule was applied to one clinic only. | Applied to all 20 branch-clinic cells; 4 are withheld. |
| 18, 25 | Monthly patients ran in tens of thousands (about 800,000 a year; Jeddah alone 410,000). | Seasonal shapes kept and rescaled to each branch's annual total. 2023 is back-cast from 2024 with the notebook's 6.9% growth. |
| 19 | "Expected" grew 6.9% a year while actual patients fell 0.4% in 2025. | Expected is now each year's total spread by season; the notebook's surge months are kept and flagged. |
| 20 | 2025 satisfaction [4.6, 4.4, 4.0, 3.8] reversed the reference [3.1, 3.9, 4.2, 4.3]. | 2025 taken from the reference; 2024 keeps the notebook's own +0.1 change. |
| 21 | "Tilal - Complaint Rates" [4.6, 4.4, 4.0, 3.8, 5.2] were copies of satisfaction scores. | Replaced with the computed rates. |
| 22 | The sort read `ascending` from cell 14 (`False`) while `descending = True` went unused. | Sorting is explicit. |
| 23-24, 26-27 | Four versions of one chart, and a shared-scale panel that flattened Abha. | Kept the clearest versions: sorted bars, a lollipop-bubble chart and free-scale panels. |
| 28 | Satisfaction 4.01, 3.15 and 4.50 matched no other table. | Uses the weighted hospital figure (3.52, 3.62, 3.72); the misleading-axis lesson is kept. |
| 29 | 258,000, 250,000 and 242,000 patients a year. | Uses the real yearly totals (68,663, 73,400, 73,079). |
| 30 | Branch figures in thousands contradicted the annual totals; `%pip install` ran inside the notebook. | Uses the yearly table; the packages moved to `requirements.txt`. |

**Across the notebook:**
- One configuration file holds every input.
- Imports are no longer repeated in every cell.
- Names are consistent (`branch`, never `origin`).
- One colour palette is used throughout.
- **16 automated tests** check the consistency. For example:
  - the clinics of each branch add up to the branch total;
  - the months add up to the year;
  - the hospital equals the sum of its branches;
  - only the surge months are flagged.

### Where the notebook had no figure

The dashboard needs two figures that the notebook does not give. Both are documented, reproducible
allocations; they are not observations.

- **Patients by branch and clinic.** The hospital-wide clinic mix is varied per branch with a fixed random
  seed (42). It is then fitted by iterative proportional fitting, so the totals match both the branch
  totals and the clinic totals exactly.
- **Complaints by branch and clinic.** Each clinic's complaints are shared in proportion to patients ×
  (5 − satisfaction score) of the branch. Branches with less satisfied patients therefore receive more
  complaints. The dental row keeps the notebook's own branch weights.

---

## Source code and data pipeline

| File | Role |
|---|---|
| `fch/config.py` | Every input number, next to the notebook cell it came from. |
| `fch/data.py` | Builds all tables: branches, clinics, branch × clinic, monthly, yearly and the daily simulation. |
| `fch/quality.py` | The data-quality exercise: plant problems, profile them, clean them. |
| `fch/analysis.py` | KPIs, correlations, the answered questions and the bilingual one-line insights. |
| `fch/charts.py` | The 18 figures, with the shared dark theme. |
| `build.py` | Writes `data/*.csv`, `figures/*.png` and `dashboard/data.js`. |
| `tools/make_map.py` | Writes `dashboard/map.js` from Natural Earth country shapes. |
| `notebooks/first_care_hospital.ipynb` | The cleaned notebook, executed from top to bottom. |
| `tests/test_consistency.py` | 16 tests that keep the tables consistent. |

---

## Business impact

The dashboard helps hospital management to:

- **Fix the emergency department first.** It produces 55% of all complaints and the highest rate. Riyadh
  Emergency (44.5 per 1,000) is the single most urgent unit.
- **Review Jeddah Dental.** Its rate of 47.4 per 1,000 is the highest cell in the hospital.
- **Lift satisfaction in Riyadh.** It is the largest branch with the lowest score (3.1), and it pulls the
  hospital average down.
- **Raise insurance approval in Abha.** It is only 30% against 95% in Khobar, which may explain its low
  spend per patient.
- **Plan for the season.** Staff up for May to August, and prepare for the October surges seen in 2024 and
  2025.
- **Read the numbers honestly.**
  - Use rates, not counts, to compare clinics.
  - Use medians for bills.
  - Start bar axes at zero.
  - Withhold rates built on too few cases.

---

## Technologies used

- **Language:** Python 3.9+
- **Data:** pandas, NumPy
- **Figures:** Matplotlib, with `arabic-reshaper` and `python-bidi` for Arabic labels
- **Notebook:** Jupyter (runs in Google Colab or locally)
- **Dashboard:** HTML, CSS and JavaScript with inline SVG, and no libraries
- **Map:** Natural Earth country shapes (public domain)
- **Font:** IBM Plex Sans Arabic, for Arabic and English
- **Testing:** pytest
- **Hosting and version control:** Git, GitHub and GitHub Pages

---

## Dataset description

All tables are in [`data/`](data) as CSV files.

| File | Rows | Contents |
|---|---:|---|
| `branches.csv` | 4 | Per branch: Arabic name, location, patients in 2024 and 2025, spend, spend per patient, insurance approval, satisfaction in 2024 and 2025, complaints and complaint rate. |
| `clinics.csv` | 5 | Per clinic: patients, complaints, rate per 1,000, and share of patients and complaints. |
| `branch_clinic.csv` | 20 | Per branch and clinic: patients, complaints, rate, and whether the rate is published. |
| `monthly.csv` | 144 | Monthly patients per branch, 2023 to 2025, with the expected value and any surge. |
| `hospital_monthly.csv` | 36 | Hospital monthly patients, expected value, year-on-year growth, excess and seasonal index. |
| `yearly.csv` | 12 | Patients and satisfaction per branch and year. |
| `hospital_yearly.csv` | 3 | Hospital patients, weighted satisfaction and running total per year. |
| `daily_clinic_load.csv` | 1,825 | Simulated 2025 daily demand, capacity and utilisation per clinic. |

Clinics: Orthopedic, Dental, Physiotherapy, Surgery and Emergency.

---

## Brand: logo and theme

<img src="assets/logo-mark.svg" alt="First Care Hospital logo" width="96" align="right">

The logo is a medical cross made of **four rounded arms, one for each branch**, around a **white centre:
the patient**. The top arm is green, the hospital's accent colour; the other three are shades of blue.
The Arabic name used in the dashboard is **مستشفى الرعاية الأولى**.

| Role | Colour |
|---|---|
| Page background | `#050C1C` (deep navy) |
| Card surface | `#0B1A36` to `#0F2349` |
| Card border | `#1D4A8C`, with a moving `#5AA9FF` to `#47CD89` light |
| Accent | `#47CD89` (green) |
| Main data colour | `#338CED` (blue) |
| Branch colours | Riyadh `#338CED`, Jeddah `#E76624`, Khobar `#9887EF`, Abha `#00A888` |

---

## Project structure

```text
first-care-hospital/
├── README.md
├── requirements.txt
├── build.py                      # rebuilds data, figures and dashboard data
├── index.html                    # forwards GitHub Pages to the dashboard
├── fch/                          # the analysis package
│   ├── config.py
│   ├── data.py
│   ├── quality.py
│   ├── analysis.py
│   └── charts.py
├── notebooks/
│   ├── first_care_hospital.ipynb         # cleaned and executed
│   └── original/First_care_Hospital.ipynb  # the exercise as received
├── data/                         # 8 CSV tables
├── figures/                      # 18 PNG figures
├── dashboard/
│   ├── index.html                # the dashboard
│   ├── app.js                    # charts, map, routing, clock
│   ├── data.js                   # generated by build.py
│   ├── map.js                    # generated by tools/make_map.py
│   └── logo-mark.svg
├── assets/                       # logo, banner, dashboard previews
├── tools/make_map.py
└── tests/test_consistency.py
```

---

## How to run

1. **Clone the repository:**

   ```bash
   git clone https://github.com/AsimMasmali/first-care-hospital.git
   cd first-care-hospital
   ```

2. **Open the dashboard:** open `dashboard/index.html` in a browser, or use the live link above.

3. **Install the packages:**

   ```bash
   python -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt
   ```

4. **Rebuild the tables, figures and dashboard data:**

   ```bash
   python build.py
   ```

5. **Run the tests:**

   ```bash
   pytest -q
   ```

6. **Run the notebook:** open `notebooks/first_care_hospital.ipynb` in Jupyter or Google Colab and run
   all cells. In Colab, upload the `fch/` folder next to the notebook first.

---

## Notes and limitations

- **The data are fictional**, written for a data-analysis exercise.
- **Correlations across four branches** describe those four points only.
- **Three figures are allocated, not observed:** the branch-by-clinic breakdown, the monthly split and the
  daily simulation. Each follows a documented rule with a fixed random seed, so every run gives the same
  numbers.

---


## Author

**[@AsimMasmali](https://github.com/AsimMasmali)**
