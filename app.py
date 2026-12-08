import re
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ==============================================================================
# PAGE CONFIGURATION & EDITORIAL STYLING (HIGH-CONTRAST LIGHT THEME SAFE)
# ==============================================================================
st.set_page_config(
    page_title="AI: Engine of Growth or Catalyst for Inequality?",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
<style>
    /* Force clean light editorial surface & crisp typography even under OS dark mode */
    .stApp {
        background-color: #F8FAFC;
        color: #0F172A;
    }
    section[data-testid="stSidebar"] {
        background-color: #FFFFFF;
        border-right: 1px solid #E2E8F0;
    }
    section[data-testid="stSidebar"] * {
        color: #1E293B;
    }
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 3rem;
        max-width: 1460px;
    }
    footer, #MainMenu { visibility: hidden; }

    /* Ensure native Streamlit labels and headings stay readable */
    h1, h2, h3, h4, .stMarkdown p, .stMarkdown li,
    .stRadio label, .stSelectbox label, .stMultiSelect label,
    .stSlider label, .stCheckbox label, .stToggle label {
        color: #0F172A !important;
    }

    /* Hero Banner */
    .hero-box {
        background: linear-gradient(135deg, #0B132B 0%, #1E3A8A 62%, #2563EB 100%);
        padding: 2rem 2.4rem;
        border-radius: 16px;
        color: #FFFFFF !important;
        margin-bottom: 1.4rem;
        box-shadow: 0 14px 30px -8px rgba(15, 23, 42, 0.32);
    }
    .hero-kicker {
        font-size: 0.76rem;
        letter-spacing: 0.16em;
        text-transform: uppercase;
        color: #93C5FD !important;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }
    .hero-title {
        font-size: 2.05rem;
        font-weight: 800;
        line-height: 1.18;
        margin-bottom: 0.55rem;
        letter-spacing: -0.02em;
        color: #FFFFFF !important;
    }
    .hero-subtitle {
        font-size: 1.02rem;
        color: #DBEAFE !important;
        margin: 0;
        line-height: 1.45;
    }

    /* KPI Cards */
    .kpi-card {
        background: #FFFFFF;
        padding: 1.15rem 1.35rem;
        border-radius: 14px;
        border: 1px solid #E2E8F0;
        border-left: 5px solid #2563EB;
        box-shadow: 0 4px 14px rgba(15, 23, 42, 0.05);
        margin-bottom: 1rem;
        transition: transform 0.15s ease, box-shadow 0.15s ease;
        height: 100%;
    }
    .kpi-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 22px rgba(15, 23, 42, 0.10);
    }
    .kpi-card.emerald { border-left-color: #10B981; }
    .kpi-card.amber   { border-left-color: #F59E0B; }
    .kpi-card.crimson { border-left-color: #EF4444; }
    .kpi-label {
        font-size: 0.74rem;
        text-transform: uppercase;
        letter-spacing: 0.07em;
        color: #64748B !important;
        font-weight: 700;
    }
    .kpi-value {
        font-size: 1.9rem;
        font-weight: 800;
        color: #0F172A !important;
        margin: 0.18rem 0;
        letter-spacing: -0.02em;
    }
    .kpi-delta {
        font-size: 0.84rem;
        color: #475569 !important;
    }

    /* Narrative & Caveat Boxes */
    .story-box {
        background: #EFF6FF;
        border-left: 4px solid #2563EB;
        padding: 1.1rem 1.4rem;
        border-radius: 0 12px 12px 0;
        margin: 0.6rem 0 1.25rem 0;
        color: #1E293B !important;
        font-size: 0.96rem;
        line-height: 1.55;
    }
    .story-box strong { color: #1E3A8A !important; }
    .story-box em { color: #1D4ED8 !important; font-style: italic; }

    .paradox-strip {
        display: flex;
        gap: 1rem;
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 0.9rem 1.25rem;
        margin-bottom: 1rem;
        flex-wrap: wrap;
        justify-content: space-between;
    }
    .paradox-item { flex: 1; min-width: 180px; }
    .paradox-kicker {
        font-size: 0.72rem;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        color: #64748B !important;
        font-weight: 700;
    }
    .paradox-num {
        font-size: 1.35rem;
        font-weight: 800;
        color: #0F172A !important;
    }
    .paradox-sub {
        font-size: 0.8rem;
        color: #475569 !important;
    }

    .caveat {
        background: #FFFBEB;
        border-left: 4px solid #F59E0B;
        padding: 0.75rem 1.1rem;
        border-radius: 0 10px 10px 0;
        color: #78350F !important;
        font-size: 0.85rem;
        margin: 0.35rem 0 1rem 0;
        line-height: 1.45;
    }
    .caveat strong { color: #78350F !important; }
    .chart-note {
        color: #64748B !important;
        font-size: 0.82rem;
        margin: -0.25rem 0 1.15rem 0;
    }

    /* Navigation Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 6px;
        border-bottom: 1px solid #CBD5E1;
        flex-wrap: wrap;
    }
    .stTabs [data-baseweb="tab"] {
        background: #FFFFFF;
        border-radius: 10px 10px 0 0;
        padding: 0.6rem 1.1rem;
        border: 1px solid #CBD5E1;
        border-bottom: none;
        font-weight: 600;
    }
    .stTabs [data-baseweb="tab"] p {
        color: #334155 !important;
    }
    .stTabs [aria-selected="true"] {
        background: #1E3A8A !important;
        border-color: #1E3A8A !important;
    }
    .stTabs [aria-selected="true"] p {
        color: #FFFFFF !important;
    }

    /* Verdict cards */
    .verdict-card {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-left: 5px solid #2563EB;
        border-radius: 10px;
        padding: 0.95rem 1.15rem;
        margin-bottom: 0.85rem;
        color: #1E293B !important;
        font-size: 0.93rem;
        line-height: 1.5;
    }
    .verdict-card.amber { border-left-color: #F59E0B; }
    .verdict-card.crimson { border-left-color: #EF4444; }
    .verdict-card.emerald { border-left-color: #10B981; }
    .verdict-card strong { color: #0F172A !important; }
</style>
""",
    unsafe_allow_html=True,
)

# ==============================================================================
# CONSTANTS & VISUAL VOCABULARY
# ==============================================================================
COUNTRY_COLORS = {
    "France": "#2563EB",
    "Germany": "#10B981",
    "Spain": "#F59E0B",
    "Italy": "#EF4444",
    "EU-27 Average": "#7C3AED",
}
COUNTRY_NAMES = {
    "FR": "France",
    "DE": "Germany",
    "ES": "Spain",
    "IT": "Italy",
    "EU27_2020": "EU-27 Average",
}
TARGET_GEOS = list(COUNTRY_NAMES.keys())
TARGET_YEARS = [2021, 2022, 2023, 2024, 2025]
FONT = "Inter, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"

# Global benchmark constant (not in Eurostat CSVs) — Stanford AI Index 2026
STANFORD_INVEST_BN = 581.7

PLOT_CONFIG = {
    "displaylogo": False,
    "modeBarButtonsToRemove": ["lasso2d", "select2d"],
    "toImageButtonOptions": {"format": "png", "scale": 2},
}

VAR_LABELS = {
    "ai_total": "AI adoption — all firms 10+ (%)",
    "ai_small": "AI adoption — small firms 10–49 (%)",
    "ai_large": "AI adoption — large firms 250+ (%)",
    "ai_gap_large_small": "Large–small adoption gap (pp)",
    "prod_hourly_idx": "Real hourly productivity (Index 2015=100)",
    "prod_hourly_growth": "Real hourly productivity growth (%)",
    "ulc_hourly_idx": "Nominal unit labour cost (Index 2015=100)",
    "ulc_hourly_growth": "Nominal unit labour cost growth (%)",
    "ai_job_postings_pct": "AI job postings (% of online ads)",
    "job_vacancy_rate": "Job vacancy rate (%)",
    "poverty_arop": "At-risk-of-poverty rate AROP (%)",
    "mfg_emp_share": "Manufacturing share of employment (%)",
}

CORR_COLS = [
    "ai_total",
    "ai_gap_large_small",
    "prod_hourly_growth",
    "ulc_hourly_growth",
    "ai_job_postings_pct",
    "job_vacancy_rate",
    "poverty_arop",
    "mfg_emp_share",
]

ST_VERSION = tuple(int(x) for x in re.findall(r"\d+", st.__version__)[:2])
NEW_WIDTH_API = ST_VERSION >= (1, 49)


# ==============================================================================
# HELPER FUNCTIONS
# ==============================================================================
def show(fig, key):
    """Render a Plotly chart full-width across Streamlit versions."""
    if NEW_WIDTH_API:
        st.plotly_chart(fig, width="stretch", config=PLOT_CONFIG, key=key)
    else:
        st.plotly_chart(fig, use_container_width=True, config=PLOT_CONFIG, key=key)


def show_df(df, **kwargs):
    if NEW_WIDTH_API:
        st.dataframe(df, width="stretch", **kwargs)
    else:
        st.dataframe(df, use_container_width=True, **kwargs)


def style(fig, height=460, title=None, legend_bottom=False, top=68):
    fig.update_layout(
        template="plotly_white",
        font=dict(family=FONT, size=13, color="#1E293B"),
        height=height,
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        margin=dict(l=20, r=25, t=top, b=24),
        title=dict(
            text=title,
            x=0.01,
            xanchor="left",
            font=dict(size=15.5, color="#0F172A"),
        )
        if title
        else None,
        hoverlabel=dict(bgcolor="#FFFFFF", font_size=13, bordercolor="#CBD5E1", font_color="#0F172A"),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=-0.24,
            xanchor="center",
            x=0.5,
            title_text="",
        )
        if legend_bottom
        else dict(title_text=""),
    )
    fig.update_xaxes(showline=True, linecolor="#CBD5E1", gridcolor="#EEF2F7", zeroline=False)
    fig.update_yaxes(showline=False, gridcolor="#EEF2F7", zeroline=False)
    return fig


def fmt(x, nd=1, suffix="", plus=False):
    if x is None or pd.isna(x):
        return "n/a"
    sign = "+" if plus and x > 0 else ""
    return f"{sign}{x:.{nd}f}{suffix}"


def kpi(label, value, delta, cls=""):
    st.markdown(
        f"""
        <div class="kpi-card {cls}">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-delta">{delta}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def corr_stats(x: pd.Series, y: pd.Series):
    d = pd.concat([x, y], axis=1).dropna()
    n = len(d)
    if n < 4 or d.iloc[:, 0].std() == 0 or d.iloc[:, 1].std() == 0:
        return np.nan, np.nan, n
    return d.corr().iloc[0, 1], d.corr(method="spearman").iloc[0, 1], n


def strength_label(r):
    if r is None or pd.isna(r):
        return "undetermined"
    a = abs(r)
    word = "very weak" if a < 0.2 else "weak" if a < 0.4 else "moderate" if a < 0.6 else "strong"
    return f"{word} {'positive' if r > 0 else 'negative'}"


def spread_labels(vals, gap):
    """Push closely spaced slopegraph labels apart so they never overlap."""
    vals = np.asarray(vals, dtype=float)
    order = np.argsort(vals)
    pos = vals[order].copy()
    adj = pos.copy()
    for i in range(1, len(adj)):
        if adj[i] - adj[i - 1] < gap:
            adj[i] = adj[i - 1] + gap
    adj += pos.mean() - adj.mean()
    out = np.empty_like(adj)
    out[order] = adj
    return out


def find_csv(stem: str) -> Path:
    base = Path(__file__).parent
    candidates = []
    for folder in (base / "data", base):
        for sep in ("$", "_"):
            candidates.append(folder / f"{stem}{sep}defaultview_linear.csv")
        candidates.append(folder / f"{stem}.csv")
    for path in candidates:
        if path.exists():
            return path
    raise FileNotFoundError(
        f"Dataset '{stem}' not found in ./data/ or project root "
        f"(checked {[c.name for c in candidates[:3]]})."
    )


def standardize_geo(series):
    mapping = {
        "France": "FR",
        "Germany": "DE",
        "Allemagne": "DE",
        "Spain": "ES",
        "Espagne": "ES",
        "Italy": "IT",
        "Italie": "IT",
        "European Union - 27 countries (from 2020)": "EU27_2020",
        "Union européenne - 27 pays (à partir de 2020)": "EU27_2020",
    }
    return series.map(mapping)


# ==============================================================================
# DATA LOADING & CLEANING PIPELINE (7 DATASETS)
# ==============================================================================
@st.cache_data(show_spinner="Loading Eurostat & Lightcast/OWID datasets…")
def load_all_data():
    # 1. AI adoption by firm size (isoc_eb_ai)
    raw = pd.read_csv(find_csv("isoc_eb_ai"))
    raw["geo"] = standardize_geo(raw["geo"])
    df_ai = (
        raw[
            raw["geo"].isin(TARGET_GEOS)
            & raw["TIME_PERIOD"].isin(TARGET_YEARS)
            & raw["indic_is"].str.startswith("Enterprises using at least one of the AI technologies")
        ]
        .pivot_table(index=["geo", "TIME_PERIOD"], columns="size_emp", values="OBS_VALUE")
        .reset_index()
        .rename(
            columns={
                "TIME_PERIOD": "year",
                "10 persons employed or more": "ai_total",
                "From 10 to 49 persons employed": "ai_small",
                "From 50 to 249 persons employed": "ai_medium",
                "250 persons employed or more": "ai_large",
            }
        )
    )
    df_ai["ai_gap_large_small"] = df_ai["ai_large"] - df_ai["ai_small"]

    # 2. AI adoption by NACE sector (isoc_eb_ain2)
    raw = pd.read_csv(find_csv("isoc_eb_ain2"))
    raw["geo"] = standardize_geo(raw["geo"])
    df_sec = raw[
        raw["geo"].isin(TARGET_GEOS)
        & raw["TIME_PERIOD"].isin(TARGET_YEARS)
        & raw["indic_is"].str.startswith("Enterprises using at least one of the AI technologies")
        & ~raw["nace_r2"].str.startswith("All activities")
    ].copy()
    sector_map = {
        "Information and communication": "ICT & Media",
        "Professional, scientific and technical activities": "Scientific & Tech",
        "Administrative and support service activities": "Admin & Support",
        "Electricity, gas, steam and air conditioning supply": "Energy Supply",
        "Manufacturing": "Manufacturing",
        "Wholesale and retail trade; repair of motor vehicles and motorcycles": "Wholesale & Retail",
        "Transportation and storage": "Transport & Storage",
        "Real estate activities": "Real Estate",
        "Water supply; sewerage, waste management and remediation activities": "Water & Waste",
        "Accommodation and food service activities": "Hospitality",
        "Construction": "Construction",
    }
    df_sec["sector"] = df_sec["nace_r2"].map(sector_map).fillna(df_sec["nace_r2"])
    df_sec["country_name"] = df_sec["geo"].map(COUNTRY_NAMES)
    df_sec = df_sec[["geo", "country_name", "TIME_PERIOD", "sector", "OBS_VALUE"]].rename(
        columns={"TIME_PERIOD": "year", "OBS_VALUE": "ai_adoption"}
    )

    # 3. Productivity & nominal unit labour costs (nama_10_lp_ulc)
    raw = pd.read_csv(find_csv("nama_10_lp_ulc"))
    raw["geo"] = standardize_geo(raw["geo"])
    sub = raw[raw["geo"].isin(TARGET_GEOS)].copy()
    prod = sub["na_item"] == "Real labour productivity per hour worked"
    ulc = sub["na_item"] == "Nominal unit labour cost based on hours worked"
    idx = sub["unit"] == "Index, 2015=100"
    gr = sub["unit"] == "Percentage change on previous period"
    sub["metric"] = np.select(
        [prod & idx, prod & gr, ulc & idx, ulc & gr],
        ["prod_hourly_idx", "prod_hourly_growth", "ulc_hourly_idx", "ulc_hourly_growth"],
        default="other",
    )
    df_ulc = (
        sub[sub["metric"] != "other"]
        .pivot_table(index=["geo", "TIME_PERIOD"], columns="metric", values="OBS_VALUE")
        .reset_index()
        .rename(columns={"TIME_PERIOD": "year"})
    )

    # 4. Employment & manufacturing share — ages 15–64 (lfsa_egan2)
    raw = pd.read_csv(find_csv("lfsa_egan2"))
    raw["geo"] = standardize_geo(raw["geo"])
    df_emp = (
        raw[
            raw["geo"].isin(TARGET_GEOS)
            & raw["TIME_PERIOD"].isin(TARGET_YEARS)
            & (raw["sex"] == "Total")
            & raw["nace_r2"].isin(["Total - all NACE activities", "Manufacturing"])
        ]
        .pivot_table(index=["geo", "TIME_PERIOD"], columns="nace_r2", values="OBS_VALUE")
        .reset_index()
        .rename(columns={"TIME_PERIOD": "year"})
    )
    df_emp["mfg_emp_share"] = df_emp["Manufacturing"] / df_emp["Total - all NACE activities"] * 100

    # 5. Job vacancy rate — annual mean of unadjusted quarters, excluding partial 2026 (jvs_q_r21)
    raw = pd.read_csv(find_csv("jvs_q_r21"))
    raw["geo"] = standardize_geo(raw["geo"])
    sub = raw[
        raw["geo"].isin(TARGET_GEOS)
        & raw["TIME_PERIOD"].str.match(r"^202[1-5]")
        & (raw["indic_em"] == "Taux de vacances d'emplois")
        & (raw["sizeclas"] == "10 salariés ou plus")
        & raw["s_adj"].str.startswith("Données non ajustées")
    ].copy()
    sub["year"] = sub["TIME_PERIOD"].str[:4].astype(int)
    sub["group"] = np.select(
        [
            sub["nace_r2_1"] == "Industrie et services marchands",
            sub["nace_r2_1"] == "Industrie et construction",
            sub["nace_r2_1"].str.startswith("Industrie, construction et services"),
        ],
        ["Industry & market services", "Industry & construction", "Whole economy"],
        default="other",
    )
    sub = sub[sub["group"] != "other"]
    df_jvs_sec = (
        sub.groupby(["geo", "year", "group"], as_index=False)["OBS_VALUE"]
        .mean()
        .rename(columns={"OBS_VALUE": "job_vacancy_rate"})
    )
    df_jvs_sec["country_name"] = df_jvs_sec["geo"].map(COUNTRY_NAMES)
    df_jvs = df_jvs_sec[df_jvs_sec["group"] == "Industry & market services"][
        ["geo", "year", "job_vacancy_rate"]
    ].reset_index(drop=True)

    # 6. At-risk-of-poverty rate AROP at 60% of national median income (ilc_li02)
    raw = pd.read_csv(find_csv("ilc_li02"))
    raw["geo"] = standardize_geo(raw["geo"])
    df_pov = raw[
        raw["geo"].isin(TARGET_GEOS)
        & raw["TIME_PERIOD"].isin(TARGET_YEARS)
        & (raw["statinfo"] == "Revenu équivalent médian")
        & (raw["unit"] == "Pourcentage")
        & (raw["sex"] == "Total")
        & (raw["age"] == "Total")
    ][["geo", "TIME_PERIOD", "OBS_VALUE"]].rename(
        columns={"TIME_PERIOD": "year", "OBS_VALUE": "poverty_arop"}
    )

    # 7. AI job postings share — Lightcast via Our World in Data
    raw = pd.read_csv(find_csv("share-artificial-intelligence-job-postings"))
    raw["geo"] = raw["Code"].map({"FRA": "FR", "DEU": "DE", "ESP": "ES", "ITA": "IT"})
    df_owid = raw[raw["geo"].isin(TARGET_GEOS)].copy()
    df_owid["country_name"] = df_owid["geo"].map(COUNTRY_NAMES)
    df_owid = df_owid.rename(
        columns={
            "Year": "year",
            "Share of artificial intelligence jobs among all job postings": "ai_job_postings_pct",
        }
    )[["geo", "country_name", "year", "ai_job_postings_pct"]]

    # Consolidated Master Panel (2021–2025)
    grid = pd.MultiIndex.from_product([TARGET_GEOS, TARGET_YEARS], names=["geo", "year"]).to_frame(
        index=False
    )
    ulc_cols = ["geo", "year", "prod_hourly_idx", "prod_hourly_growth", "ulc_hourly_idx", "ulc_hourly_growth"]
    master = (
        grid.merge(df_ai, on=["geo", "year"], how="left")
        .merge(df_ulc[ulc_cols], on=["geo", "year"], how="left")
        .merge(df_emp[["geo", "year", "mfg_emp_share"]], on=["geo", "year"], how="left")
        .merge(df_jvs, on=["geo", "year"], how="left")
        .merge(df_pov, on=["geo", "year"], how="left")
        .merge(df_owid[["geo", "year", "ai_job_postings_pct"]], on=["geo", "year"], how="left")
    )
    master["country_name"] = master["geo"].map(COUNTRY_NAMES)
    return master, df_sec, df_owid, df_jvs_sec


try:
    df_master, df_sec, df_owid_hist, df_jvs_sec = load_all_data()
except FileNotFoundError as err:
    st.error(f"**Missing dataset.** {err}\n\nPlace the 7 CSV files in `./data/` or alongside `app.py`.")
    st.stop()

AI_YEARS = sorted(df_master.dropna(subset=["ai_total"])["year"].unique().tolist())
FIRST_AI_YEAR = min(AI_YEARS)
LATEST_AI_YEAR = max(AI_YEARS)
ALL_COUNTRIES = list(COUNTRY_COLORS.keys())

# ==============================================================================
# SIDEBAR CONTROLS
# ==============================================================================
st.session_state.setdefault("countries", ALL_COUNTRIES)
st.session_state.setdefault("focus_year", LATEST_AI_YEAR)
st.session_state.setdefault("show_notes", True)


def reset_filters():
    st.session_state["countries"] = ALL_COUNTRIES
    st.session_state["focus_year"] = LATEST_AI_YEAR
    st.session_state["show_notes"] = True


with st.sidebar:
    st.markdown("## 🎛️ Study Controls")
    selected_countries = st.multiselect("Economies in scope", options=ALL_COUNTRIES, key="countries")
    focus_year = st.select_slider(
        "Reference wave (sectors & firm gap)",
        options=AI_YEARS,
        key="focus_year",
        help="Available Eurostat AI survey waves in this extract: 2021, 2023, 2024, 2025.",
    )
    show_notes = st.toggle("Show narrative boxes", key="show_notes")
    st.button("↺ Reset filters", on_click=reset_filters, use_container_width=True)
    st.markdown("---")
    st.markdown("**Visual Architecture (8 Unique Charts)**")
    st.caption(
        "1. Slopegraph · 2. Treemap · 3. Bubble Plot · 4. Dumbbell Chart · "
        "5. Multi-Line Chart · 6. Grouped Bar Chart · 7. Connected Scatter · 8. Correlation Heatmap"
    )
    st.markdown("---")
    st.caption(
        "**Sources:** Eurostat (`isoc_eb_ai`, `isoc_eb_ain2`, `nama_10_lp_ulc`, "
        "`lfsa_egan2`, `jvs_q_r21`, `ilc_li02`), Lightcast via OWID (CC BY-ND 4.0), "
        "Stanford AI Index 2026 (global corporate benchmark)."
    )

if not selected_countries:
    st.warning("Select at least one economy in the sidebar to display the study.")
    st.stop()

df_m_filt = df_master[df_master["country_name"].isin(selected_countries)]
df_o_filt = df_owid_hist[df_owid_hist["country_name"].isin(selected_countries)]
countries_only = [c for c in selected_countries if c != "EU-27 Average"]

# ==============================================================================
# HERO BANNER & TOP ECONOMIC KPI CARDS
# ==============================================================================
st.markdown(
    """
<div class="hero-box">
    <div class="hero-kicker">Empirical Economic Study · Europe · 2014–2025</div>
    <div class="hero-title">Is Artificial Intelligence a Driver of Economic Development, or a Catalyst for Inequality?</div>
    <p class="hero-subtitle">Tracing the transmission channel from $581.7B in global corporate capital to European firm adoption, hourly productivity, labour-market tightness, and poverty risk across France, Germany, Spain, Italy, and the EU-27.</p>
</div>
""",
    unsafe_allow_html=True,
)

eu = df_master[df_master["geo"] == "EU27_2020"].set_index("year")


def eu_val(col, yr):
    return eu.loc[yr, col] if yr in eu.index else np.nan


ai_now, ai_base = eu_val("ai_total", focus_year), eu_val("ai_total", FIRST_AI_YEAR)
gap_now, gap_base = eu_val("ai_gap_large_small", focus_year), eu_val("ai_gap_large_small", FIRST_AI_YEAR)
pov_now, pov_base = eu_val("poverty_arop", focus_year), eu_val("poverty_arop", FIRST_AI_YEAR)

k1, k2, k3, k4 = st.columns(4)
with k1:
    kpi(
        "Global Corporate AI Capital",
        f"${STANFORD_INVEST_BN:,.1f}B",
        "Global benchmark · Stanford AI Index 2026 (not EU-only)",
    )
with k2:
    kpi(
        f"EU-27 AI Adoption ({focus_year})",
        fmt(ai_now, 1, "%"),
        f"{fmt(ai_now - ai_base, 1, ' pp', plus=True)} vs. {FIRST_AI_YEAR} · enterprises with 10+ staff",
        "emerald",
    )
with k3:
    kpi(
        f"Firm-Size Chasm ({focus_year})",
        fmt(gap_now, 1, " pp", plus=True),
        f"Large (250+) vs. Small (10–49) · {fmt(gap_now - gap_base, 1, ' pp', plus=True)} vs. {FIRST_AI_YEAR}",
        "amber",
    )
with k4:
    kpi(
        f"EU-27 Poverty Risk ({focus_year})",
        fmt(pov_now, 1, "%"),
        f"{fmt(pov_now - pov_base, 1, ' pp', plus=True)} vs. {FIRST_AI_YEAR} · official AROP (60% median)",
        "crimson",
    )

# ==============================================================================
# NAVIGATION TABS (4 ACTS · 8 UNIQUE VISUALIZATIONS)
# ==============================================================================
tab1, tab2, tab3, tab4 = st.tabs(
    [
        "🌍 Act I · The Diffusion Shock (2 Charts)",
        "⚙️ Act II · Productivity & Firm Chasm (2 Charts)",
        "⚖️ Act III · Labour & Social Filter (3 Charts)",
        "🧭 Synthesis · The Verdict (1 Chart)",
    ]
)

# ------------------------------------------------------------------------------
# ACT I: THE DIFFUSION SHOCK (CHART 1: SLOPEGRAPH | CHART 2: TREEMAP)
# ------------------------------------------------------------------------------
with tab1:
    if show_notes:
        sec_eu_latest = (
            df_sec[(df_sec["geo"] == "EU27_2020") & (df_sec["year"] == focus_year)]
            .dropna(subset=["ai_adoption"])
            .sort_values("ai_adoption", ascending=False)
        )
        top_sec = sec_eu_latest.iloc[0] if len(sec_eu_latest) else None
        bot_sec = sec_eu_latest.iloc[-1] if len(sec_eu_latest) else None
        sec_text = (
            f"Yet diffusion is profoundly uneven: <strong>{top_sec['sector']} ({top_sec['ai_adoption']:.1f}%)</strong> "
            f"operates nearly six times ahead of <strong>{bot_sec['sector']} ({bot_sec['ai_adoption']:.1f}%)</strong>."
            if top_sec is not None and bot_sec is not None
            else ""
        )
        st.markdown(
            f"""
            <div class="story-box">
                <strong>Act I — An Asymmetric Technological Shock.</strong> Every general-purpose technology begins with a capital surge:
                global corporate AI investment reached <strong>${STANFORD_INVEST_BN:,.1f}B</strong> in 2025. On the ground in Europe,
                enterprise adoption more than doubled in four years—from <strong>{fmt(ai_base, 1, '%')}</strong> in {FIRST_AI_YEAR}
                to <strong>{fmt(eu_val('ai_total', LATEST_AI_YEAR), 1, '%')}</strong> in {LATEST_AI_YEAR}. {sec_text}
                AI is not landing like rain across the economy; it is concentrating in cognitive, capital-intensive islands.
            </div>
            """,
            unsafe_allow_html=True,
        )

    c1_left, c1_right = st.columns([1.12, 1])

    # CHART 1 — SLOPEGRAPH
    with c1_left:
        yr_a, yr_b = st.select_slider(
            "Compare two Eurostat survey waves",
            options=AI_YEARS,
            value=(FIRST_AI_YEAR, focus_year),
            key="slope_years",
        )
        df_sl = df_m_filt[df_m_filt["year"].isin([yr_a, yr_b])].dropna(subset=["ai_total"])
        names = [c for c in selected_countries if (df_sl["country_name"] == c).sum() == 2]
        if yr_a == yr_b or not names:
            st.info("Select two distinct survey years to compare adoption slopes.")
        else:
            fig1 = go.Figure()
            va = [df_sl[(df_sl.country_name == c) & (df_sl.year == yr_a)]["ai_total"].iloc[0] for c in names]
            vb = [df_sl[(df_sl.country_name == c) & (df_sl.year == yr_b)]["ai_total"].iloc[0] for c in names]
            rng = max(max(va + vb) - min(va + vb), 1.0)
            la, lb = spread_labels(va, rng * 0.07), spread_labels(vb, rng * 0.07)
            annotations = []
            for i, cname in enumerate(names):
                col = COUNTRY_COLORS[cname]
                fig1.add_trace(
                    go.Scatter(
                        x=[str(yr_a), str(yr_b)],
                        y=[va[i], vb[i]],
                        mode="lines+markers",
                        name=cname,
                        line=dict(color=col, width=4, dash="dash" if cname == "EU-27 Average" else "solid"),
                        marker=dict(size=11, line=dict(color="white", width=2)),
                        hovertemplate=f"<b>{cname}</b><br>%{{x}}: %{{y:.1f}}%<extra></extra>",
                    )
                )
                annotations.append(
                    dict(
                        x=str(yr_a),
                        y=la[i],
                        text=f"{va[i]:.1f}%",
                        showarrow=False,
                        xanchor="right",
                        xshift=-14,
                        font=dict(color=col, size=12, weight="bold"),
                    )
                )
                annotations.append(
                    dict(
                        x=str(yr_b),
                        y=lb[i],
                        text=f"<b>{cname}</b> {vb[i]:.1f}% ({vb[i] - va[i]:+.1f} pp)",
                        showarrow=False,
                        xanchor="left",
                        xshift=14,
                        font=dict(color=col, size=12),
                    )
                )
            fig1.update_layout(annotations=annotations, showlegend=False)
            fig1.update_xaxes(type="category", range=[-0.52, 2.05], showgrid=False, title="")
            fig1.update_yaxes(title="Share of enterprises using AI (%)", ticksuffix="%")
            style(fig1, 475, f"1.1 Slopegraph — The European AI Inflection ({yr_a} → {yr_b})")
            show(fig1, "chart_1_slope")

    # CHART 2 — TREEMAP
    with c1_right:
        default_idx = selected_countries.index("EU-27 Average") if "EU-27 Average" in selected_countries else 0
        tree_zone = st.selectbox("Economy displayed in sectoral treemap", selected_countries, index=default_idx, key="tree_zone")
        df_tree = df_sec[(df_sec["country_name"] == tree_zone) & (df_sec["year"] == focus_year)].dropna(
            subset=["ai_adoption"]
        )
        if df_tree.empty:
            st.info("No sectoral breakdown published for this selection.")
        else:
            fig2 = px.treemap(
                df_tree,
                path=[px.Constant(f"{tree_zone} · {focus_year} ({len(df_tree)} published NACE sectors)"), "sector"],
                values="ai_adoption",
                color="ai_adoption",
                color_continuous_scale="Blues",
            )
            fig2.update_traces(
                texttemplate="<b>%{label}</b><br>%{value:.1f}%",
                hovertemplate="<b>%{label}</b><br>AI adoption rate: %{value:.1f}%<extra></extra>",
                textfont=dict(size=13),
            )
            fig2.update_layout(coloraxis_showscale=False)
            style(fig2, 475, f"1.2 Treemap — Sectoral Concentration of AI ({tree_zone}, {focus_year})")
            show(fig2, "chart_2_treemap")

    st.markdown(
        '<div class="caveat">⚠️ <strong>Data Scope & Comparability:</strong> No 2022 wave exists in this Eurostat extract. '
        'Observed 2021→2023 dips in France (6.7% → 5.9%) and Italy (6.2% → 5.1%) should be verified against Eurostat survey metadata '
        'before inferring disadoption. Sector counts vary by confidentiality rules (11 in EU-27 & Germany; 10 in France & Spain; 9 in Italy).</div>',
        unsafe_allow_html=True,
    )

# ------------------------------------------------------------------------------
# ACT II: PRODUCTIVITY PARADOX & FIRM CHASM (CHART 3: BUBBLE | CHART 4: DUMBBELL)
# ------------------------------------------------------------------------------
with tab2:
    prod_21, prod_25 = eu_val("prod_hourly_idx", FIRST_AI_YEAR), eu_val("prod_hourly_idx", LATEST_AI_YEAR)
    ulc_21, ulc_25 = eu_val("ulc_hourly_idx", FIRST_AI_YEAR), eu_val("ulc_hourly_idx", LATEST_AI_YEAR)
    prod_cum = (prod_25 / prod_21 - 1) * 100 if pd.notna(prod_21) and prod_21 else np.nan
    ulc_cum = (ulc_25 / ulc_21 - 1) * 100 if pd.notna(ulc_21) and ulc_21 else np.nan
    ai_mult = eu_val("ai_total", LATEST_AI_YEAR) / ai_base if pd.notna(ai_base) and ai_base else np.nan

    if show_notes:
        st.markdown(
            f"""
            <div class="story-box">
                <strong>Act II — The Solow Paradox Meets a Two-Speed Corporate Landscape.</strong>
                Robert Solow famously quipped that <em>"you can see the computer age everywhere but in the productivity statistics."</em>
                Between {FIRST_AI_YEAR} and {LATEST_AI_YEAR}, EU-27 enterprise AI adoption surged <strong>{fmt(ai_mult, 1)}×</strong>,
                yet real hourly productivity rose just <strong>{fmt(prod_cum, 1, '%', plus=True)}</strong> while nominal unit labour costs climbed
                <strong>{fmt(ulc_cum, 1, '%', plus=True)}</strong> under post-Covid inflation. Rather than lifting the whole tide,
                AI is currently widening a structural chasm: large corporations are racing ahead of small firms by
                <strong>{fmt(eu_val('ai_gap_large_small', LATEST_AI_YEAR), 1, ' pp', plus=True)}</strong> in the EU-27
                (up from <strong>{fmt(gap_base, 1, ' pp', plus=True)}</strong> in {FIRST_AI_YEAR}).
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Compact EU-27 Macro Contrast Strip (keeps Productivity & ULC strictly separate)
    st.markdown(
        f"""
        <div class="paradox-strip">
            <div class="paradox-item">
                <div class="paradox-kicker">EU-27 AI Diffusion (2021 → 2025)</div>
                <div class="paradox-num" style="color:#2563EB !important;">{fmt(ai_base, 1, '%')} → {fmt(eu_val('ai_total', LATEST_AI_YEAR), 1, '%')}</div>
                <div class="paradox-sub">×{fmt(ai_mult, 1)} adoption jump across firms (10+ staff)</div>
            </div>
            <div class="paradox-item">
                <div class="paradox-kicker">EU-27 Real Hourly Productivity</div>
                <div class="paradox-num" style="color:#10B981 !important;">{fmt(prod_cum, 1, '%', plus=True)}</div>
                <div class="paradox-sub">Index {fmt(prod_21, 1)} → {fmt(prod_25, 1)} (2015=100, real output/hour)</div>
            </div>
            <div class="paradox-item">
                <div class="paradox-kicker">EU-27 Nominal Unit Labour Cost</div>
                <div class="paradox-num" style="color:#EF4444 !important;">{fmt(ulc_cum, 1, '%', plus=True)}</div>
                <div class="paradox-sub">Index {fmt(ulc_21, 1)} → {fmt(ulc_25, 1)} (kept separate from real prod.)</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c2_left, c2_right = st.columns([1.15, 1])

    # CHART 3 — BUBBLE SCATTER PLOT + OLS TRENDLINE
    with c2_left:
        ctrl_a, ctrl_b = st.columns([1.6, 1])
        with ctrl_a:
            y_metric = st.selectbox(
                "Macroeconomic outcome (Y axis)",
                ["prod_hourly_idx", "prod_hourly_growth", "ulc_hourly_idx", "ulc_hourly_growth"],
                format_func=VAR_LABELS.get,
                key="bubble_y",
            )
        with ctrl_b:
            st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)
            show_ols = st.checkbox("OLS trendline", value=True, key="bubble_ols")

        df_bub = df_m_filt[df_m_filt["geo"] != "EU27_2020"].dropna(
            subset=["ai_total", y_metric, "mfg_emp_share"]
        ).copy()

        if len(df_bub) < 3:
            st.info("Select at least one national economy (FR, DE, ES, IT) to view the bubble comparison.")
        else:
            df_bub["lbl"] = df_bub["geo"] + " '" + df_bub["year"].astype(str).str[2:]
            fig3 = px.scatter(
                df_bub,
                x="ai_total",
                y=y_metric,
                size="mfg_emp_share",
                color="country_name",
                text="lbl",
                color_discrete_map=COUNTRY_COLORS,
                size_max=34,
                labels={
                    "ai_total": "Enterprise AI adoption (%)",
                    y_metric: VAR_LABELS[y_metric],
                    "mfg_emp_share": "Manufacturing share of 15–64 employment (%)",
                    "country_name": "Country",
                },
                hover_data={"lbl": False, "year": True, "mfg_emp_share": ":.1f"},
            )
            fig3.update_traces(
                textposition="top center",
                marker=dict(opacity=0.84, line=dict(width=1.5, color="white")),
            )
            r_val, rho_val, n_val = corr_stats(df_bub["ai_total"], df_bub[y_metric])
            if show_ols and df_bub["ai_total"].nunique() > 1:
                slope, intercept = np.polyfit(df_bub["ai_total"], df_bub[y_metric], 1)
                xs = np.linspace(df_bub["ai_total"].min(), df_bub["ai_total"].max(), 30)
                fig3.add_trace(
                    go.Scatter(
                        x=xs,
                        y=slope * xs + intercept,
                        mode="lines",
                        name="Pooled OLS trend",
                        line=dict(color="#475569", dash="dash", width=2),
                        hoverinfo="skip",
                    )
                )
            fig3.update_xaxes(ticksuffix="%")
            style(
                fig3,
                475,
                f"2.1 Bubble Plot — AI Adoption vs. Macro Performance (r = {fmt(r_val, 2)}, ρ = {fmt(rho_val, 2)}, n = {n_val})",
                legend_bottom=True,
            )
            show(fig3, "chart_3_bubble")
            st.markdown(
                '<div class="chart-note">Bubble area = manufacturing share of 15–64 employment (Eurostat <code>lfsa_egan2</code>). '
                'Descriptive comparison only (n ≤ 16 observations across 4 countries × 4 survey waves; not a causal test).</div>',
                unsafe_allow_html=True,
            )

    # CHART 4 — DUMBBELL CHART (FIRM-SIZE DIVIDE)
    with c2_right:
        df_dumb = (
            df_m_filt[df_m_filt["year"] == focus_year]
            .dropna(subset=["ai_small", "ai_large"])
            .sort_values("ai_large")
        )
        if df_dumb.empty:
            st.info("No firm-size breakdown available for this selection.")
        else:
            fig4 = go.Figure()
            for _, row in df_dumb.iterrows():
                fig4.add_trace(
                    go.Scatter(
                        x=[row["ai_small"], row["ai_large"]],
                        y=[row["country_name"], row["country_name"]],
                        mode="lines",
                        line=dict(color="#CBD5E1", width=7),
                        showlegend=False,
                        hoverinfo="skip",
                    )
                )
            fig4.add_trace(
                go.Scatter(
                    x=df_dumb["ai_small"],
                    y=df_dumb["country_name"],
                    mode="markers",
                    name="Small firms (10–49 staff)",
                    marker=dict(color="#3B82F6", size=15, line=dict(color="white", width=1.5)),
                    hovertemplate="<b>%{y}</b><br>Small firms (10–49): %{x:.1f}%<extra></extra>",
                )
            )
            fig4.add_trace(
                go.Scatter(
                    x=df_dumb["ai_large"],
                    y=df_dumb["country_name"],
                    mode="markers+text",
                    name="Large firms (250+ staff)",
                    marker=dict(color="#EF4444", size=15, line=dict(color="white", width=1.5)),
                    text=[f"  +{g:.1f} pp" for g in df_dumb["ai_gap_large_small"]],
                    textposition="middle right",
                    textfont=dict(color="#991B1B", size=12, weight="bold"),
                    hovertemplate="<b>%{y}</b><br>Large firms (250+): %{x:.1f}%<extra></extra>",
                )
            )
            max_x = max(df_dumb["ai_large"].max() * 1.26, 15)
            fig4.update_xaxes(title="AI adoption rate (%)", ticksuffix="%", range=[0, max_x])
            fig4.update_yaxes(title="")
            style(fig4, 475, f"2.2 Dumbbell Chart — The Corporate Chasm ({focus_year})", legend_bottom=True)
            show(fig4, "chart_4_dumbbell")
            st.markdown(
                '<div class="chart-note">Move the sidebar <b>Reference wave</b> slider from 2021 to 2025 to watch the EU-27 '
                'firm-size chasm stretch from +22.3 pp to +38.0 pp (reaching +43.0 pp in France).</div>',
                unsafe_allow_html=True,
            )

# ------------------------------------------------------------------------------
# ACT III: LABOUR & SOCIAL FILTER (CHART 5: MULTI-LINE | CHART 6: GROUPED BAR | CHART 7: CONNECTED SCATTER)
# ------------------------------------------------------------------------------
with tab3:
    if show_notes:
        st.markdown(
            """
            <div class="story-box">
                <strong>Act III — Polarised Labour Markets & The Missing Automatic Trickle-Down.</strong>
                If AI were an automatic equaliser, rapid corporate adoption would lift wages across the board and compress poverty everywhere.
                Instead, the labour market shows a clear <em>skill-biased shift</em>—AI requirements in online job ads climbed across all four
                major European economies while structural vacancy rates remain elevated in Germany and the EU-27. On the social front,
                between 2021 and 2025, poverty trajectories diverged sharply: at-risk-of-poverty rates rose in <strong>France (+2.0 pp)</strong>
                and edged up in <strong>Germany (+0.1 pp)</strong>, while declining in <strong>Spain (−2.2 pp)</strong> and
                <strong>Italy (−1.5 pp)</strong>. Technology diffuses fast; <em>institutions and redistribution decide who benefits</em>.
            </div>
            """,
            unsafe_allow_html=True,
        )

    c3_left, c3_right = st.columns([1.05, 1])

    # CHART 5 — MULTI-LINE TIME SERIES CHART (OWID / LIGHTCAST)
    with c3_left:
        m_a, m_b = st.columns([1.05, 1.35])
        with m_a:
            owid_mode = st.radio("Display unit", ["Level (%)", "Index (2021 = 100)"], horizontal=True, key="owid_mode")
        with m_b:
            owid_years = st.slider("Period", 2014, 2025, (2018, 2025), key="owid_years")

        df_ow = df_o_filt.dropna(subset=["ai_job_postings_pct"]).copy()
        df_ow = df_ow[df_ow["year"].between(*owid_years)]
        if owid_mode.startswith("Index"):
            base_21 = df_owid_hist[df_owid_hist["year"] == 2021].set_index("country_name")["ai_job_postings_pct"]
            df_ow = df_ow[df_ow["year"] >= 2021]
            df_ow["val"] = df_ow.apply(
                lambda r: r["ai_job_postings_pct"] / base_21.get(r["country_name"], np.nan) * 100, axis=1
            )
            ylab, suf = "Index (2021 = 100)", ""
        else:
            df_ow["val"] = df_ow["ai_job_postings_pct"]
            ylab, suf = "Share of online job postings (%)", "%"

        if df_ow.empty:
            st.info("No Lightcast job-posting series for this selection (EU-27 aggregate not published in OWID extract).")
        else:
            fig5 = go.Figure()
            for cname in [c for c in selected_countries if c in df_ow["country_name"].unique()]:
                sub = df_ow[df_ow["country_name"] == cname].sort_values("year")
                fig5.add_trace(
                    go.Scatter(
                        x=sub["year"],
                        y=sub["val"],
                        mode="lines+markers",
                        name=cname,
                        line=dict(color=COUNTRY_COLORS[cname], width=3.5),
                        marker=dict(size=8, line=dict(color="white", width=1.5)),
                        hovertemplate="%{y:.2f}" + suf,
                    )
                )
            fig5.update_xaxes(dtick=1, title="")
            fig5.update_yaxes(title=ylab, ticksuffix=suf)
            fig5.update_layout(hovermode="x unified")
            style(fig5, 445, "3.1 Multi-Line Chart — Demand for AI Skills in Job Postings", legend_bottom=True)
            show(fig5, "chart_5_multiline")
            st.markdown(
                '<div class="chart-note">Independent country lines (country shares are not additive). '
                'Source: Lightcast via OWID (CC BY-ND 4.0); FR/DE/ES start in 2018, IT in 2014.</div>',
                unsafe_allow_html=True,
            )

    # CHART 6 — GROUPED BAR CHART (JOB VACANCY RATES BY SECTOR GROUP)
    with c3_right:
        jv_years = sorted(df_jvs_sec["year"].unique().tolist())
        if jv_years:
            jv_year = st.radio("Vacancy rate year", jv_years, index=len(jv_years) - 1, horizontal=True, key="jv_year")
            df_jv = df_jvs_sec[(df_jvs_sec["year"] == jv_year) & df_jvs_sec["country_name"].isin(selected_countries)]
            fig6 = px.bar(
                df_jv,
                x="country_name",
                y="job_vacancy_rate",
                color="group",
                barmode="group",
                category_orders={
                    "country_name": selected_countries,
                    "group": ["Industry & construction", "Industry & market services", "Whole economy"],
                },
                color_discrete_sequence=["#94A3B8", "#2563EB", "#0F172A"],
                labels={"country_name": "", "job_vacancy_rate": "Job vacancy rate (%)", "group": ""},
            )
            fig6.update_traces(
                hovertemplate="<b>%{x}</b><br>%{fullData.name}: %{y:.2f}%<extra></extra>",
                marker_line_color="white",
                marker_line_width=1,
            )
            fig6.update_yaxes(ticksuffix="%")
            style(fig6, 445, f"3.2 Grouped Bar Chart — Labour Tightness & Vacancies ({jv_year})", legend_bottom=True)
            show(fig6, "chart_6_grouped_bar")
            st.markdown(
                '<div class="chart-note">Eurostat <code>jvs_q_r21</code> starts in 2024 in this extract (annual mean of unadjusted '
                'quarters, firms 10+ staff; partial 2026 quarters excluded).</div>',
                unsafe_allow_html=True,
            )

    # CHART 7 — CONNECTED SCATTER PLOT (FULL WIDTH CENTREPIECE)
    incl_eu_conn = st.checkbox("Overlay EU-27 aggregate trajectory", value=False, key="conn_eu")
    conn_pool = selected_countries if incl_eu_conn else countries_only
    df_conn = (
        df_m_filt[df_m_filt["country_name"].isin(conn_pool)]
        .dropna(subset=["ai_total", "poverty_arop"])
        .sort_values(["country_name", "year"])
    )
    if df_conn.empty:
        st.info("Select at least one national economy to plot AI vs. poverty trajectories.")
    else:
        fig7 = go.Figure()
        for cname in [c for c in conn_pool if c in df_conn["country_name"].unique()]:
            sub = df_conn[df_conn["country_name"] == cname]
            col = COUNTRY_COLORS[cname]
            fig7.add_trace(
                go.Scatter(
                    x=sub["ai_total"],
                    y=sub["poverty_arop"],
                    mode="lines+markers+text",
                    name=cname,
                    line=dict(color=col, width=3.5, dash="dash" if cname == "EU-27 Average" else "solid"),
                    marker=dict(size=11, line=dict(color="white", width=1.8)),
                    text=sub["year"].astype(str).str[2:].radd("'"),
                    textposition="top center",
                    textfont=dict(size=11, color=col),
                    customdata=sub["year"],
                    hovertemplate=(
                        f"<b>{cname} · %{{customdata}}</b><br>"
                        "Enterprise AI adoption: %{x:.1f}%<br>"
                        "At-risk-of-poverty rate (AROP): %{y:.1f}%<extra></extra>"
                    ),
                )
            )
            if len(sub) >= 2:
                fig7.add_annotation(
                    x=sub["ai_total"].iloc[-1],
                    y=sub["poverty_arop"].iloc[-1],
                    ax=sub["ai_total"].iloc[-2],
                    ay=sub["poverty_arop"].iloc[-2],
                    xref="x",
                    yref="y",
                    axref="x",
                    ayref="y",
                    showarrow=True,
                    arrowhead=3,
                    arrowsize=1.35,
                    arrowwidth=2.2,
                    arrowcolor=col,
                )

        # Official dynamic EU-27 AROP reference line (exact Eurostat value, e.g. 16.3% in 2025)
        eu_pov_ref = eu_val("poverty_arop", focus_year)
        if not incl_eu_conn and pd.notna(eu_pov_ref):
            fig7.add_hline(
                y=eu_pov_ref,
                line_dash="dot",
                line_color="#7C3AED",
                line_width=2,
                annotation_text=f"Official EU-27 AROP ({focus_year}): {eu_pov_ref:.1f}%",
                annotation_position="bottom right",
                annotation_font=dict(color="#5B21B6", size=12),
            )

        r_c, rho_c, n_c = corr_stats(df_conn["ai_total"], df_conn["poverty_arop"])
        fig7.update_xaxes(title="Enterprise AI adoption (%)", ticksuffix="%")
        fig7.update_yaxes(title="At-risk-of-poverty rate — AROP (%)", ticksuffix="%")
        style(
            fig7,
            470,
            f"3.3 Connected Scatter Plot — AI Adoption vs. Poverty Risk Trajectories (2021 → 2025 · r = {fmt(r_c, 2)}, n = {n_c})",
            legend_bottom=True,
        )
        show(fig7, "chart_7_connected")
        st.markdown(
            '<div class="chart-note">If technological diffusion automatically reduced poverty, every arrow would slope downward to the right. '
            'Instead, arrows diverge (FR +2.0 pp, DE +0.1 pp vs. ES −2.2 pp, IT −1.5 pp), pointing to national tax-transfer systems as the decisive filter.</div>',
            unsafe_allow_html=True,
        )

# ------------------------------------------------------------------------------
# TAB 4: SYNTHESIS & STATISTICAL VERDICT (CHART 8: CORRELATION MATRIX HEATMAP)
# ------------------------------------------------------------------------------
with tab4:
    c4_left, c4_right = st.columns([1.15, 1])

    # CHART 8 — ANNOTATED CORRELATION MATRIX HEATMAP
    with c4_left:
        corr_method = st.radio("Correlation coefficient", ["Pearson", "Spearman"], horizontal=True, key="corr_method")
        base_df = df_master[df_master["geo"] != "EU27_2020"][CORR_COLS].astype(float)
        corr_mat = base_df.corr(method=corr_method.lower())
        notna = base_df.notna().astype(int)
        n_mat = notna.T @ notna
        short_labels = [
            "AI adoption (%)",
            "Large–small gap (pp)",
            "Hourly prod. growth",
            "ULC growth",
            "AI job postings (%)",
            "Job vacancy rate (%)",
            "Poverty risk AROP",
            "Manufacturing share",
        ]
        txt = corr_mat.round(2).astype(str).where(corr_mat.notna(), "")
        fig8 = go.Figure(
            go.Heatmap(
                z=corr_mat.values,
                x=short_labels,
                y=short_labels,
                zmin=-1,
                zmax=1,
                colorscale="RdBu_r",
                text=txt.values,
                texttemplate="%{text}",
                textfont=dict(size=12),
                customdata=n_mat.values,
                hovertemplate=(
                    "<b>%{y}</b> × <b>%{x}</b><br>"
                    + corr_method
                    + " = %{z:.2f}<br>Sample size: n = %{customdata} obs.<extra></extra>"
                ),
                colorbar=dict(title="r / ρ", thickness=14),
            )
        )
        fig8.update_yaxes(autorange="reversed")
        style(fig8, 520, f"4.1 Correlation Heatmap — {corr_method} Matrix (FR, DE, ES, IT · 2021–2025)")
        show(fig8, "chart_8_heatmap")
        st.markdown(
            '<div class="chart-note">Hover any cell to inspect exact pairwise sample size <code>n</code>. '
            'Pairs involving job vacancies (2024–2025 only, n = 8) are exploratory and statistically fragile.</div>',
            unsafe_allow_html=True,
        )

    # DYNAMIC ECONOMIC VERDICT
    with c4_right:
        st.markdown("### Final Economic Verdict")

        d_first = df_master[df_master["year"] == FIRST_AI_YEAR].set_index("geo")
        d_last = df_master[df_master["year"] == LATEST_AI_YEAR].set_index("geo")
        pov_delta = (d_last["poverty_arop"] - d_first["poverty_arop"]).drop(index="EU27_2020", errors="ignore")
        up_str = ", ".join(f"{COUNTRY_NAMES[g]} ({v:+.1f} pp)" for g, v in pov_delta[pov_delta > 0].items())
        dn_str = ", ".join(f"{COUNTRY_NAMES[g]} ({v:+.1f} pp)" for g, v in pov_delta[pov_delta <= 0].items())

        r_ap, _, n_ap = corr_stats(base_df["ai_total"], base_df["poverty_arop"])
        r_ag, _, n_ag = corr_stats(base_df["ai_total"], base_df["ai_gap_large_small"])

        st.markdown(
            f"""
            <div class="verdict-card emerald">
                <strong>1. A Powerful Engine—Still Trapped in a Solow Lag.</strong>
                Enterprise AI adoption surged across Europe from <strong>{fmt(ai_base, 1, '%')}</strong> ({FIRST_AI_YEAR})
                to <strong>{fmt(eu_val('ai_total', LATEST_AI_YEAR), 1, '%')}</strong> ({LATEST_AI_YEAR}), backed by
                <strong>${STANFORD_INVEST_BN:,.1f}B</strong> in global corporate investment. Yet aggregate EU-27 real hourly
                productivity edged up only <strong>{fmt(prod_cum, 1, '%', plus=True)}</strong> while nominal ULC climbed
                <strong>{fmt(ulc_cum, 1, '%', plus=True)}</strong>. Macroeconomic payoffs lag organisational adoption.
            </div>
            <div class="verdict-card amber">
                <strong>2. A Demonstrable Catalyst for Corporate & Sectoral Asymmetry.</strong>
                The clearest inequality signal in the data sits <em>between firms</em>: EU-27 large corporations (55.0%)
                outpace small enterprises (17.0%) by <strong>+{fmt(eu_val('ai_gap_large_small', LATEST_AI_YEAR), 1)} pp</strong>
                in {LATEST_AI_YEAR} (up from <strong>+{fmt(gap_base, 1)} pp</strong> in {FIRST_AI_YEAR}; pooled
                AI × Gap link: <strong>{strength_label(r_ag)}</strong>, r = {fmt(r_ag, 2)}, n = {n_ag}).
                ICT & Media (62.5%) and Scientific & Tech (40.4%) pull far ahead of Construction (10.8%), Transport (11.2%),
                and Hospitality (12.0%).
            </div>
            <div class="verdict-card crimson">
                <strong>3. No Uniform Social Dividend—Institutions Decide.</strong>
                Between {FIRST_AI_YEAR} and {LATEST_AI_YEAR}, poverty risk rose in <strong>{up_str}</strong> and fell in
                <strong>{dn_str}</strong> (EU-27: <strong>{fmt(eu_val('poverty_arop', LATEST_AI_YEAR) - pov_base, 1, ' pp', plus=True)}</strong>,
                at <strong>{fmt(eu_val('poverty_arop', LATEST_AI_YEAR), 1, '%')}</strong>). Across the panel, AI adoption and poverty show a
                <strong>{strength_label(r_ap)}</strong> association (r = {fmt(r_ap, 2)}, n = {n_ap}). AI neither automatically
                erases nor uniformly worsens poverty—making <strong>SME digital diffusion and targeted reskilling</strong> the
                decisive European policy levers.
            </div>
            """,
            unsafe_allow_html=True,
        )

        with st.expander("📋 Methodological Caveats & Transparency"):
            st.markdown(
                """
                - **Descriptive, not causal:** Four national economies across four AI survey waves cannot isolate causal effects without econometric controls.
                - **Missing 2022 wave:** No 2022 AI enterprise wave is present in the Eurostat extract; observed 2021→2023 dips in France and Italy should be checked against Eurostat questionnaire metadata.
                - **Productivity vs. ULC:** Real hourly productivity and nominal unit labour costs are analysed separately rather than combined into a mixed real/nominal ratio.
                - **Labour indicators:** `lfsa_egan2` covers ages 15–64; `jvs_q_r21` starts in 2024 (partial 2026 quarters excluded); Lightcast/OWID tracks skill mentions in online ads, not net employment destruction.
                - **Global capital benchmark:** The $581.7B Stanford AI Index 2026 figure is a global corporate investment constant, not a European series.
                """
            )

    with st.expander("📂 Inspect & Export Consolidated Master Panel (CSV)"):
        show_df(df_m_filt.round(2), hide_index=True)
        st.download_button(
            "⬇️ Download consolidated master panel (CSV)",
            df_m_filt.round(3).to_csv(index=False).encode("utf-8"),
            file_name="ai_europe_master_panel.csv",
            mime="text/csv",
        )
