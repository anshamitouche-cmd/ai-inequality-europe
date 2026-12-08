# Is Artificial Intelligence a Driver of Economic Development, or a Catalyst for Inequality?

An interactive macroeconomic and social data visualization dashboard (2014–2025) examining the diffusion of Artificial Intelligence across **France, Germany, Spain, Italy, and the EU-27 average**, and exploring its empirical relationships with labour productivity, firm-size concentration, labour market skill demand, and monetary poverty risk.

Built with **Streamlit** and **Plotly**, the application follows *From Data to Viz* principles with **8 distinct visualization types (zero visual repetition)** organized into a 4-tab economic narrative.

---

## 1. Research Question & Narrative Architecture

While global corporate AI investment reached **\$581.7 billion in 2025** (entered as a global reference constant `STANFORD_INVEST_BN` in `app.py` from the *Stanford AI Index Report 2026*, not loaded from a local CSV file), how this capital wave translates into firm-level diffusion and social outcomes across Europe remains an open empirical question. The dashboard structures official European statistics into four acts:

1. **Act I — The Diffusion Shock (2 Charts):** Tracks the post-generative-AI acceleration in enterprise adoption (2021–2025) via a customizable **Slopegraph** and maps sectoral concentration across NACE Rev. 2 industries via a **Treemap**.
2. **Act II — Productivity & Firm Chasm (2 Charts):** Contrasts EU-27 AI diffusion with real hourly labour productivity and nominal unit labour costs (a descriptive *Solow-paradox-type* comparison rather than a formal econometric test given the $n \le 16$ country-wave sample) using a **Bubble Plot with pooled OLS trendline**, paired with a **Dumbbell Chart** quantifying the widening adoption gap between large enterprises (250+ employees) and small firms (10–49 employees).
3. **Act III — Labour & Social Filter (3 Charts):** Examines skill-biased demand in online job postings (2014–2025) through a **Multi-Line Chart**, labour market tightness via a **Grouped Bar Chart** of job vacancy rates, and the social trickle-down hypothesis via a **Connected Scatter Plot** tracing national AI adoption against official at-risk-of-poverty (AROP) trajectories.
4. **Synthesis — The Verdict (1 Chart):** Summarizes linear and rank associations across all indicators in a switchable **Pearson / Spearman Correlation Heatmap** (displaying exact pairwise sample sizes $n$ on hover), accompanied by a dynamic economic verdict and direct CSV export of the consolidated panel.

---

## 2. Key Empirical Results (2021–2025)

All figures below are computed directly from the Eurostat extracts included in this repository:

| Indicator | Entity | 2021 | 2025 | Change (2021 → 2025) |
| :--- | :--- | :---: | :---: | :---: |
| **Enterprise AI adoption** (`10+` employees) | EU-27 Average | 7.7% | 20.0% | **+12.3 pp** |
| **Large vs. small firm adoption gap** (`250+` vs. `10–49`) | EU-27 Average | +22.3 pp | +38.0 pp | **+15.7 pp** |
| **Real hourly labour productivity** (`Index 2015=100`) | EU-27 Average | — | — | **+1.3%** |
| **Nominal unit labour cost, hours-based** (`Index 2015=100`) | EU-27 Average | — | — | **+18.8%** |
| **At-risk-of-poverty rate (AROP)** | France | 14.3% | 16.3% | **+2.0 pp** |
| **At-risk-of-poverty rate (AROP)** | Germany | 16.0% | 16.1% | **+0.1 pp** |
| **At-risk-of-poverty rate (AROP)** | Spain | 21.7% | 19.5% | **−2.2 pp** |
| **At-risk-of-poverty rate (AROP)** | Italy | 20.1% | 18.6% | **−1.5 pp** |
| **At-risk-of-poverty rate (AROP)** | EU-27 Average | 16.8% | 16.3% | **−0.5 pp** |

* **Sectoral Leaders vs. Laggards (EU-27, 2025):** Adoption is highest in **ICT & Media** (62.5%), **Scientific & Technical activities** (40.4%), and **Energy Supply** (33.6%), whereas **Construction** (10.8%), **Transport & Storage** (11.2%), and **Hospitality** (12.0%) remain furthest behind.

---

## 3. Data Sources & Indicators

The consolidated analytical panel combines **seven primary CSV datasets** (six Eurostat tables and one Lightcast / Our World in Data series) plus the external Stanford AI Index global benchmark:

| Dataset Stem | Provider | Indicator, Scope & Coverage | Analytical Role |
| :--- | :--- | :--- | :--- |
| **`isoc_eb_ai`** | Eurostat | Share of enterprises using at least one AI technology by **firm size** (`10–49`, `50–249`, `250+` employees), waves `2021`, `2023`, `2024`, `2025`. | Measures national AI diffusion (Chart 1.1) and computes the **Large–Small Firm Adoption Gap** in pp (Chart 2.2). |
| **`isoc_eb_ain2`** | Eurostat | Enterprise AI adoption by **NACE Rev. 2 sector** (`2021`, `2023`, `2024`, `2025`). Covers **11 sectors** for EU-27 and Germany, **10** for France and Spain, and **9** for Italy (due to Eurostat confidentiality/reliability suppression). | Maps sectoral concentration in the interactive Treemap (Chart 1.2). |
| **`nama_10_lp_ulc`** | Eurostat | **Real labour productivity per hour worked** and **nominal unit labour cost based on hours worked** (`Index 2015=100` and annual `%` change), `2021–2025`. | Feeds the EU-27 macro contrast strip and the Act II Bubble Plot (Chart 2.1). |
| **`lfsa_egan2`** | Eurostat | Employment by NACE activity for the population aged **15–64 years** (`Total` sex), `2021–2025`. | Computes the **manufacturing share of total employment (%)** used to scale bubble sizes in Act II (Chart 2.1). |
| **`jvs_q_r21`** | Eurostat | Quarterly **job vacancy rate** (`%`, unadjusted data, firms with `10+` employees) across 3 broad NACE groupings (`2024–2025`; partial `2026` quarters excluded). | Aggregated into annual means to measure labour market tightness (Chart 3.2). |
| **`ilc_li02`** | Eurostat | **At-risk-of-poverty rate (AROP)** at the threshold of **60% of national median equivalised disposable income** (`Total` sex, `Total` age), `2021–2025`. | Tracks monetary poverty risk against AI adoption trajectories and provides the official dynamic EU-27 reference line (Chart 3.3). |
| **`share-artificial-intelligence-job-postings`** | Lightcast / Our World in Data | Share of online job postings requiring at least one AI skill (`%`), `2014–2025` (Italy starts in `2014`; France, Germany, and Spain start in `2018`). | Measures employer demand for AI competencies in online recruitment (Chart 3.1). |

---

## 4. Visual Architecture (8 Unique Charts)

| # | Tab | Chart Type | Interactive Features |
| :---: | :--- | :--- | :--- |
| **1.1** | Act I | **Slopegraph** | Dual-year wave selector (`2021` to `2025`) with automatic anti-overlap label positioning (`spread_labels`). |
| **1.2** | Act I | **Treemap** | Economy selector (`EU-27 Average`, `France`, `Germany`, `Spain`, `Italy`) synced with the reference wave slider. |
| **2.1** | Act II | **Bubble Plot + OLS** | Selectable Y-axis (`Real Hourly Productivity` or `Nominal ULC`, in index or annual `%` change), toggleable pooled OLS trendline, and live Pearson $r$, Spearman $\rho$, and $n$. |
| **2.2** | Act II | **Dumbbell Chart** | Synced with the sidebar reference wave slider to track the widening gap between small (`10–49`) and large (`250+`) firms. |
| **3.1** | Act III | **Multi-Line Chart** | Switch between `Level (%)` and `Index (2021 = 100)` with a custom period slider (`2014–2025`). |
| **3.2** | Act III | **Grouped Bar Chart** | Year selector (`2024` / `2025`) comparing vacancy rates across `Industry & construction`, `Industry & market services`, and `Whole economy`. |
| **3.3** | Act III | **Connected Scatter Plot** | Directional `2021 → 2025` trajectories with optional EU-27 overlay and official dynamic EU-27 AROP reference line. |
| **4.1** | Synthesis | **Correlation Heatmap** | Switchable **Pearson** / **Spearman** matrix with exact pairwise observation counts $n$ displayed on hover. |

Additional sidebar controls include a multi-economy filter, a reference wave slider, a toggle for **narrative boxes**, and a one-click filter reset button, plus a full **CSV export** (`ai_europe_master_panel.csv`) in the Synthesis tab.

---

## 5. How to Read the Indicators

* **Why Productivity and Unit Labour Costs Are Kept Separate (Act II):** Dividing a real volume index (`Real labour productivity per hour worked, 2015=100`) by a nominal price-wage index (`Nominal unit labour cost, 2015=100`) produces a hybrid ratio that mixes physical efficiency with nominal wage inflation and lacks a standard macroeconomic interpretation. Both series are therefore kept strictly separate—in the EU-27 macro contrast strip and as independent selectable outcomes in Chart 2.1.
* **AI Job Postings vs. Job Vacancy Rates (Act III):** The OWID/Lightcast indicator measures the *composition* of online job ads (share requiring AI skills, hence non-additive across countries and plotted as independent lines rather than stacked areas), whereas Eurostat's `jvs_q_r21` measures overall *unfilled labour demand* across broad economic sectors.

---

## 6. Methodological Caveats

* **Descriptive, Not Causal:** The core panel covers 4 national economies across 4 AI survey waves ($n \le 16$) without econometric control variables; all bivariate relationships are descriptive.
* **Missing 2022 Wave & 2021–2023 Dips:** No 2022 wave is present in this Eurostat AI extract. Slight 2021→2023 declines observed in France (6.7% → 5.9%) and Italy (6.2% → 5.1%) are reported as observed values; potential causes (such as questionnaire or scope revisions) should be verified against official Eurostat reference metadata.
* **Global vs. European Benchmark:** The **\$581.7B** figure (`STANFORD_INVEST_BN` in `app.py`) reflects global corporate AI investment from the *Stanford AI Index 2026* and is neither a European series nor a local CSV file.

---

## 7. Technical Environment, Execution & Licenses

### Flexible File Lookup
The `find_csv()` helper in `app.py` automatically resolves datasets stored either inside a `./data/` subfolder or at the repository root, and accepts both `$` and `_` separators in Eurostat filenames (e.g., `isoc_eb_ai$defaultview_linear.csv` or `isoc_eb_ai_defaultview_linear.csv`).

### Tested Dependencies (`requirements.txt`)
```text
streamlit>=1.40
pandas>=2.0
numpy>=1.24
plotly>=5.20
```

### Local Execution
```bash
pip install -r requirements.txt
streamlit run app.py
```

### Data Licenses
* **Eurostat Datasets:** Reused under the [Eurostat Copyright and Reuse Policy](https://ec.europa.eu/eurostat/about-us/policies/copyright) (free reuse permitted with source acknowledgement).
* **AI Job Postings Dataset:** Provided by Lightcast via Our World in Data (`share-artificial-intelligence-job-postings.csv`) under the **Creative Commons Attribution-NoDerivatives 4.0 International (CC BY-ND 4.0)** license, as specified in `share-artificial-intelligence-job-postings.metadata.json`.
