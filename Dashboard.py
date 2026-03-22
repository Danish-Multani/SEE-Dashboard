import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Heinz SEE Dashboard",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Source+Sans+3:wght@300;400;600&display=swap');

    html, body, [class*="css"] { font-family: 'Source Sans 3', sans-serif; background-color: #FAFAFA; }

    /* App background */
    .stApp { background-color: #FAFAFA !important; }
    [data-testid="stAppViewContainer"] { background-color: #FAFAFA !important; }

    /* Remove dark header bar completely */
    header[data-testid="stHeader"] { display: none !important; }
    [data-testid="stHeader"] { display: none !important; }
    [data-testid="stToolbar"] { display: none !important; }

    /* Hide Streamlit branding */
    #MainMenu { visibility: hidden !important; }
    footer { visibility: hidden !important; }
    .stDeployButton { display: none !important; }

    /* STATIC SIDEBAR - non collapsible */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #C41230 0%, #8B0D20 100%) !important;
        min-width: 300px !important;
        max-width: 300px !important;
        transform: none !important;
        transition: none !important;
        display: block !important;
    }
    section[data-testid="stSidebar"][aria-expanded="false"] {
        display: block !important;
        min-width: 300px !important;
        max-width: 300px !important;
    }
    /* Hide collapse/expand toggle button */
    [data-testid="collapsedControl"] { display: none !important; }
    button[kind="header"] { display: none !important; }

    /* Sidebar text */
    section[data-testid="stSidebar"] * { color: white !important; }
    section[data-testid="stSidebar"] .stMultiSelect [data-baseweb="select"] > div,
    section[data-testid="stSidebar"] .stSelectbox [data-baseweb="select"] > div {
        background-color: rgba(255,255,255,0.15) !important;
        border-color: rgba(255,255,255,0.3) !important;
    }
    section[data-testid="stSidebar"] [data-baseweb="tag"] {
        background-color: rgba(255,255,255,0.25) !important;
        border-color: rgba(255,255,255,0.4) !important;
    }
    section[data-testid="stSidebar"] [data-baseweb="popover"] { background-color: #8B0D20 !important; }
    section[data-testid="stSidebar"] [role="option"] { background-color: #8B0D20 !important; color: white !important; }
    section[data-testid="stSidebar"] [role="option"]:hover { background-color: rgba(255,255,255,0.2) !important; }
    section[data-testid="stSidebar"] input { background-color: rgba(255,255,255,0.15) !important; color: white !important; }

    /* Main header */
    .main-header {
        background: linear-gradient(135deg, #C41230 0%, #8B0D20 60%, #5a0814 100%);
        padding: 2.5rem 2rem; border-radius: 12px; margin-bottom: 1.5rem;
    }
    .main-header h1 { font-family: 'Playfair Display', serif; color: white !important; font-size: 2.2rem; margin: 0; }
    .main-header p { color: rgba(255,255,255,0.8) !important; margin: 0.3rem 0 0 0; font-size: 1rem; }
    .cmu-badge {
        display: inline-block; background: rgba(255,255,255,0.2); color: white;
        padding: 0.2rem 0.8rem; border-radius: 20px; font-size: 0.8rem;
        font-weight: 600; letter-spacing: 1px; text-transform: uppercase; margin-bottom: 0.8rem;
    }

    /* Metric cards */
    .metric-card {
        background: white; border-radius: 12px; padding: 1.3rem 1.5rem;
        box-shadow: 0 2px 12px rgba(0,0,0,0.07); border-left: 4px solid #C41230; margin-bottom: 0.5rem;
    }
    .metric-card .label { font-size: 0.78rem; color: #888; text-transform: uppercase; letter-spacing: 1px; font-weight: 600; margin-bottom: 0.3rem; }
    .metric-card .value { font-family: 'Playfair Display', serif; font-size: 2.2rem; color: #C41230; line-height: 1; font-weight: 700; }
    .metric-card .delta { font-size: 0.82rem; margin-top: 0.3rem; font-weight: 600; }
    .delta-up { color: #2ecc71; }
    .delta-down { color: #e74c3c; }

    /* Section headers */
    .section-header {
        font-family: 'Playfair Display', serif; color: #1a1a1a; font-size: 1.4rem;
        font-weight: 700; margin: 1.5rem 0 1rem 0; padding-bottom: 0.5rem; border-bottom: 2px solid #C41230;
    }

    /* Alert boxes */
    .alert-box {
        background: #fff5f5; border: 1px solid #ffcccc; border-left: 4px solid #C41230;
        border-radius: 8px; padding: 1rem 1.2rem; margin-bottom: 0.8rem;
    }
    .alert-box .alert-title { font-weight: 700; color: #C41230; font-size: 0.9rem; margin-bottom: 0.2rem; }
    .alert-box .alert-text { color: #555; font-size: 0.85rem; }

    /* Pills */
    .pill { display: inline-block; padding: 0.2rem 0.7rem; border-radius: 20px; font-size: 0.75rem; font-weight: 600; margin-right: 0.3rem; }
    .pill-red { background: #fff0f0; color: #C41230; }
    .pill-green { background: #f0fff4; color: #27ae60; }
    .pill-gray { background: #f5f5f5; color: #666; }

    /* Footer */
    .footer { text-align: center; color: #aaa; font-size: 0.78rem; padding: 1.5rem 0 0.5rem 0; border-top: 1px solid #eee; margin-top: 2rem; }
</style>
""", unsafe_allow_html=True)

# ── CONSTANTS ─────────────────────────────────────────────────────────────────
YEAR_1 = "Year 1"
YEAR_2 = "Year 2"
PROGRAMS = ["MISM", "MSPPM", "MSHCA", "MSAIM", "MSIT", "MMM"]
PROGRAM_FULL = {
    "MISM": "Information Systems & Management",
    "MSPPM": "Public Policy & Management",
    "MSHCA": "Health Care Analytics & IT",
    "MSAIM": "AI Systems Management",
    "MSIT": "Information Technology",
    "MMM": "Medical Management"
}
SEMESTERS = ["Fall 2024", "Spring 2025", "Fall 2025", "Spring 2026"]
NATIONALITIES = [
    "Domestic", "International - Asia", "International - Europe",
    "International - Africa", "International - Americas"
]
RESOURCES = [
    "CaPS Counseling", "Academic Advising", "Be Well Newsletter",
    "Emergency Support", "Graduate Lounge", "Food Pantry"
]
CMU_COLORS = ["#C41230", "#8B0D20", "#E8889A", "#F5C0C0", "#2C3E50", "#7F8C8D"]
CMU_RED = "#C41230"

# ── SYNTHETIC DATA ────────────────────────────────────────────────────────────
rng = np.random.default_rng(42)

N = 300
df = pd.DataFrame({
    "student_id": range(1, N + 1),
    "program": rng.choice(PROGRAMS, N, p=[0.25, 0.20, 0.15, 0.15, 0.15, 0.10]),
    "semester": rng.choice(SEMESTERS, N),
    "nationality": rng.choice(NATIONALITIES, N, p=[0.45, 0.25, 0.12, 0.10, 0.08]),
    "year": rng.choice([YEAR_1, YEAR_2], N, p=[0.55, 0.45]),
    "wellbeing_score": np.clip(rng.normal(65, 15, N), 20, 100),
    "anxiety_level": np.clip(rng.normal(55, 18, N), 10, 100),
    "stress_level": np.clip(rng.normal(60, 16, N), 10, 100),
    "belonging_score": np.clip(rng.normal(68, 14, N), 20, 100),
    "academic_confidence": np.clip(rng.normal(70, 12, N), 25, 100),
    "survey_completed": rng.choice([True, False], N, p=[0.62, 0.38]),
})

intl_mask = df["nationality"] != "Domestic"
df.loc[intl_mask, "anxiety_level"] = np.clip(
    df.loc[intl_mask, "anxiety_level"] + rng.normal(8, 3, intl_mask.sum()), 10, 100)
df.loc[intl_mask, "stress_level"] = np.clip(
    df.loc[intl_mask, "stress_level"] + rng.normal(6, 3, intl_mask.sum()), 10, 100)
df.loc[intl_mask, "belonging_score"] = np.clip(
    df.loc[intl_mask, "belonging_score"] - rng.normal(7, 3, intl_mask.sum()), 20, 100)

y1_mask = df["year"] == YEAR_1
df.loc[y1_mask, "anxiety_level"] = np.clip(
    df.loc[y1_mask, "anxiety_level"] + rng.normal(5, 2, y1_mask.sum()), 10, 100)

score_cols = ["wellbeing_score", "anxiety_level", "stress_level", "belonging_score", "academic_confidence"]
df[score_cols] = df[score_cols].round(1)

resource_data = []
for prog in PROGRAMS:
    for res in RESOURCES:
        if res == "CaPS Counseling":
            base = float(rng.uniform(15, 45))
        elif res == "Academic Advising":
            base = float(rng.uniform(50, 85))
        else:
            base = float(rng.uniform(25, 75))
        resource_data.append({"program": prog, "resource": res, "usage_pct": round(base, 1)})
resource_df = pd.DataFrame(resource_data)

trend_data = []
for sem in SEMESTERS:
    s = df[df["semester"] == sem]
    trend_data.append({
        "semester": sem,
        "wellbeing": round(float(s["wellbeing_score"].mean()), 1),
        "anxiety": round(float(s["anxiety_level"].mean()), 1),
        "stress": round(float(s["stress_level"].mean()), 1),
        "belonging": round(float(s["belonging_score"].mean()), 1),
    })
trend_df = pd.DataFrame(trend_data)

survey_df = df.groupby("program").agg(
    total=("student_id", "count"),
    completed=("survey_completed", "sum")
).reset_index()
survey_df["participation_pct"] = (survey_df["completed"] / survey_df["total"] * 100).round(1)


def cmu_style(fig, title=""):
    fig.update_layout(
        font={"family": "Source Sans 3, sans-serif", "color": "#1a1a1a", "size": 12},
        title={"text": title, "font": {"size": 14, "color": "#1a1a1a"}},
        paper_bgcolor="white",
        plot_bgcolor="white",
        margin={"l": 40, "r": 20, "t": 40 if title else 20, "b": 40},
    )
    fig.update_xaxes(gridcolor="#f0f0f0", color="#1a1a1a", tickfont={"color": "#1a1a1a"})
    fig.update_yaxes(gridcolor="#f0f0f0", color="#1a1a1a", tickfont={"color": "#1a1a1a"})
    return fig


# ── SIDEBAR ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center;padding:1rem 0 1.5rem'>
        <div style='font-size:2.5rem'>🎓</div>
        <div style='font-size:1.2rem;font-weight:700'>SEE Dashboard</div>
        <div style='font-size:0.75rem;opacity:0.8'>Heinz College · CMU</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")
    selected_programs = st.multiselect("Programs", PROGRAMS, default=PROGRAMS)
    selected_semester = st.selectbox("Semester", ["All Semesters"] + SEMESTERS)
    selected_nationality = st.multiselect("Nationality Group", NATIONALITIES, default=NATIONALITIES)
    st.markdown("---")
    page = st.radio(
        "",
        ["📈 Overview", "🎓 Program Analysis", "🌍 Demographics",
         "📋 Survey Participation", "🏥 Resource Reach", "💡 Recommendations"],
        label_visibility="collapsed"
    )
    st.markdown("---")
    st.markdown("""
    <div style='font-size:0.72rem;opacity:0.7;line-height:1.6'>
        <b>Access:</b> Dr. Basma &amp; Annie Julian only
    </div>
    """, unsafe_allow_html=True)

# ── FILTER ────────────────────────────────────────────────────────────────────
fdf = df[
    (df["program"].isin(selected_programs)) &
    (df["nationality"].isin(selected_nationality))
    # (df["year"].isin(selected_year))
]
if selected_semester != "All Semesters":
    fdf = fdf[fdf["semester"] == selected_semester]

# ── HEADER ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="main-header">
    <div class="cmu-badge">Carnegie Mellon University</div>
    <h1>Student Experience &amp; Engagement</h1>
    <p>Heinz College · Real-time Dashboard · Dr. Basma &amp; Annie Julian · Spring 2026</p>
</div>
""", unsafe_allow_html=True)

# ── OVERVIEW ──────────────────────────────────────────────────────────────────
if page == "📈 Overview":
    c1, c2, c3, c4, c5, c6 = st.columns(6)
    metrics = [
        (c1, "Total Students", f"{len(fdf)}", "+12 vs last sem", "up"),
        (c2, "Well-being", f"{fdf['wellbeing_score'].mean():.0f}/100", "+3.2 pts", "up"),
        (c3, "Anxiety", f"{fdf['anxiety_level'].mean():.0f}/100", "+5.1 pts", "down"),
        (c4, "Stress", f"{fdf['stress_level'].mean():.0f}/100", "-2.3 pts", "up"),
        (c5, "Belonging", f"{fdf['belonging_score'].mean():.0f}/100", "+1.8 pts", "up"),
        (c6, "Survey Rate", f"{fdf['survey_completed'].mean() * 100:.0f}%", "-4% vs last", "down"),
    ]
    for col, label, val, delta, d in metrics:
        dc = "delta-up" if d == "up" else "delta-down"
        arrow = "↑" if d == "up" else "↓"
        with col:
            st.markdown(
                f'<div class="metric-card">'
                f'<div class="label">{label}</div>'
                f'<div class="value">{val}</div>'
                f'<div class="delta {dc}">{arrow} {delta}</div>'
                f'</div>',
                unsafe_allow_html=True
            )

    st.markdown('<div class="section-header">Trend Analysis</div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)

    with c1:
        fig = go.Figure()
        for m, col in [("wellbeing", CMU_RED), ("belonging", "#8B0D20"),
                       ("anxiety", "#E8889A"), ("stress", "#F5C0C0")]:
            fig.add_trace(go.Scatter(
                x=trend_df["semester"], y=trend_df[m], name=m.title(),
                line={"color": col, "width": 2.5}, mode="lines+markers",
                marker={"size": 7}
            ))
        fig.update_layout(
            height=340, paper_bgcolor="white", plot_bgcolor="white",
            font={"color": "#1a1a1a", "size": 12},
            title={"text": "Metrics Over Time", "font": {"color": "#1a1a1a", "size": 14}},
            legend={"orientation": "h", "yanchor": "bottom", "y": -0.35,
                    "xanchor": "center", "x": 0.5, "font": {"color": "#1a1a1a", "size": 11}},
            margin={"l": 40, "r": 20, "t": 40, "b": 90},
            xaxis={"color": "#1a1a1a", "gridcolor": "#f0f0f0", "tickfont": {"color": "#1a1a1a"}},
            yaxis={"color": "#1a1a1a", "gridcolor": "#f0f0f0", "range": [45, 80],
                   "tickfont": {"color": "#1a1a1a"}},
        )
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        pa = fdf.groupby("program")[score_cols].mean().reset_index()
        fig = go.Figure()
        for m, col in [("wellbeing_score", CMU_RED), ("anxiety_level", "#8B0D20"),
                       ("stress_level", "#E8889A"), ("belonging_score", "#2C3E50")]:
            fig.add_trace(go.Bar(
                name=m.replace("_score", "").replace("_level", "").title(),
                x=pa["program"], y=pa[m], marker_color=col
            ))
        fig.update_layout(
            barmode="group", height=340, paper_bgcolor="white", plot_bgcolor="white",
            font={"color": "#1a1a1a", "size": 12},
            title={"text": "Program Comparison", "font": {"color": "#1a1a1a", "size": 14}},
            legend={"orientation": "h", "yanchor": "bottom", "y": -0.35,
                    "xanchor": "center", "x": 0.5, "font": {"color": "#1a1a1a", "size": 11}},
            margin={"l": 40, "r": 20, "t": 40, "b": 90},
            xaxis={"color": "#1a1a1a", "gridcolor": "#f0f0f0", "tickfont": {"color": "#1a1a1a"}},
            yaxis={"color": "#1a1a1a", "gridcolor": "#f0f0f0", "range": [0, 90],
                   "tickfont": {"color": "#1a1a1a"}},
        )
        st.plotly_chart(fig, use_container_width=True)

    st.markdown('<div class="section-header">⚠️ Early Warning Signals</div>', unsafe_allow_html=True)
    ha = fdf[fdf["anxiety_level"] > 75]
    lb = fdf[fdf["belonging_score"] < 45]
    iy1 = fdf[(fdf["nationality"] != "Domestic") & (fdf["year"] == YEAR_1)]
    c1, c2, c3 = st.columns(3)
    with c1:
        prog = ha["program"].mode()[0] if len(ha) > 0 else "N/A"
        st.markdown(
            f'<div class="alert-box"><div class="alert-title">🔴 High Anxiety Students</div>'
            f'<div class="alert-text"><b>{len(ha)} students</b> anxiety above 75/100. '
            f'Highest in <b>{prog}</b>.</div></div>',
            unsafe_allow_html=True
        )
    with c2:
        intl_pct = float((lb["nationality"] != "Domestic").mean() * 100) if len(lb) > 0 else 0.0
        st.markdown(
            f'<div class="alert-box"><div class="alert-title">🔴 Low Belonging Score</div>'
            f'<div class="alert-text"><b>{len(lb)} students</b> below 45/100. '
            f'<b>{intl_pct:.0f}%</b> are international.</div></div>',
            unsafe_allow_html=True
        )
    with c3:
        anx = float(iy1["anxiety_level"].mean()) if len(iy1) > 0 else 0.0
        st.markdown(
            f'<div class="alert-box"><div class="alert-title">🟡 Int\'l Year 1 At Risk</div>'
            f'<div class="alert-text"><b>{len(iy1)} students</b> averaging anxiety '
            f'<b>{anx:.0f}/100</b> — above college average.</div></div>',
            unsafe_allow_html=True
        )

# ── PROGRAM ANALYSIS ──────────────────────────────────────────────────────────
elif page == "🎓 Program Analysis":
    st.markdown('<div class="section-header">Program-Level Analysis</div>', unsafe_allow_html=True)
    ps = fdf.groupby("program").agg(
        students=("student_id", "count"),
        wellbeing=("wellbeing_score", "mean"),
        anxiety=("anxiety_level", "mean"),
        stress=("stress_level", "mean"),
        belonging=("belonging_score", "mean"),
        academic_confidence=("academic_confidence", "mean"),
    ).reset_index().round(1)

    metric = st.selectbox(
        "Metric:",
        ["wellbeing", "anxiety", "stress", "belonging", "academic_confidence"],
        format_func=lambda x: x.replace("_", " ").title()
    )
    c1, c2 = st.columns([3, 2])
    with c1:
        colors = [
            CMU_RED if v == ps[metric].min()
            else "#8B0D20" if v == ps[metric].max()
            else "#E8889A"
            for v in ps[metric]
        ]
        fig = go.Figure(go.Bar(
            x=ps["program"], y=ps[metric], marker_color=colors,
            text=ps[metric], textposition="outside",
            textfont={"color": "#1a1a1a", "size": 12}
        ))
        fig.update_layout(height=380, yaxis_range=[0, 100])
        cmu_style(fig, f"{metric.replace('_', ' ').title()} by Program")
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        st.markdown("**Program Snapshot**")
        for _, row in ps.iterrows():
            ap = "pill-red" if row["anxiety"] > 65 else "pill-green"
            wp = "pill-green" if row["wellbeing"] > 65 else "pill-red"
            st.markdown(
                f"<div style='background:white;border-radius:8px;padding:0.8rem 1rem;"
                f"box-shadow:0 2px 8px rgba(0,0,0,0.06);margin-bottom:0.6rem'>"
                f"<div style='font-weight:700;font-size:0.9rem;color:#1a1a1a'>{row['program']} "
                f"<span style='color:#888;font-size:0.78rem;font-weight:400'>"
                f"· {PROGRAM_FULL[row['program']]}</span></div>"
                f"<div style='margin-top:0.4rem'>"
                f"<span class='pill {wp}'>WB:{row['wellbeing']}</span>"
                f"<span class='pill {ap}'>ANX:{row['anxiety']}</span>"
                f"<span class='pill pill-gray'>{row['students']} students</span>"
                f"</div></div>",
                unsafe_allow_html=True
            )

    st.markdown('<div class="section-header">Radar — Multi-Metric View</div>', unsafe_allow_html=True)
    cats = ["Well-being", "Belonging", "Academic Conf.", "Low Anxiety", "Low Stress"]
    fig = go.Figure()
    for i, prog in enumerate(ps["program"]):
        row = ps[ps["program"] == prog].iloc[0]
        vals = [
            row["wellbeing"], row["belonging"], row["academic_confidence"],
            100 - row["anxiety"], 100 - row["stress"]
        ]
        fig.add_trace(go.Scatterpolar(
            r=vals + [vals[0]], theta=cats + [cats[0]], name=prog,
            line={"color": CMU_COLORS[i], "width": 2},
            fill="toself", fillcolor=CMU_COLORS[i], opacity=0.15
        ))
    fig.update_layout(
        polar={
            "radialaxis": {"visible": True, "range": [0, 100], "tickfont": {"color": "#1a1a1a"}},
            "angularaxis": {"tickfont": {"color": "#1a1a1a"}},
        },
        height=450, paper_bgcolor="white",
        font={"color": "#1a1a1a"},
        legend={"font": {"color": "#1a1a1a"}},
    )
    st.plotly_chart(fig, use_container_width=True)

# ── DEMOGRAPHICS ──────────────────────────────────────────────────────────────
elif page == "🌍 Demographics":
    st.markdown('<div class="section-header">Demographics &amp; Belonging Analysis</div>',
                unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        ns = fdf.groupby("nationality").agg(
            count=("student_id", "count"),
            belonging=("belonging_score", "mean"),
            anxiety=("anxiety_level", "mean")
        ).reset_index().round(1)
        fig = px.bar(
            ns, x="nationality", y="belonging", color="anxiety",
            color_continuous_scale=[[0, "#2ecc71"], [0.5, "#f39c12"], [1, CMU_RED]],
            title="Belonging by Nationality Group"
        )
        fig.update_layout(height=350, xaxis_tickangle=-20)
        cmu_style(fig)
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        yn = fdf.groupby(["year", "nationality"]).agg(
            anxiety=("anxiety_level", "mean"),
            belonging=("belonging_score", "mean")
        ).reset_index().round(1)
        fig = px.scatter(
            yn, x="belonging", y="anxiety", color="year", symbol="nationality",
            color_discrete_map={YEAR_1: CMU_RED, YEAR_2: "#8B0D20"},
            title="Belonging vs Anxiety"
        )
        fig.update_traces(marker={"size": 12})
        fig.update_layout(height=350)
        cmu_style(fig)
        st.plotly_chart(fig, use_container_width=True)

    iy1_anx = float(fdf[(fdf["nationality"] != "Domestic") & (fdf["year"] == YEAR_1)]["anxiety_level"].mean())
    dom_anx = float(fdf[fdf["nationality"] == "Domestic"]["anxiety_level"].mean())
    gap = iy1_anx - dom_anx
    st.markdown(
        f"<div style='background:linear-gradient(135deg,#fff5f5,#fff);border-radius:12px;"
        f"padding:1.5rem;border:1px solid #ffcccc'>"
        f"<div style='font-family:Playfair Display,serif;font-size:1.1rem;font-weight:700;"
        f"color:#C41230;margin-bottom:0.5rem'>🔍 Key Insight — International Student Gap</div>"
        f"<div style='color:#444;font-size:0.92rem;line-height:1.7'>"
        f"International Year 1 students report average anxiety of <b>{iy1_anx:.1f}/100</b> vs "
        f"<b>{dom_anx:.1f}/100</b> for domestic students. This <b>{gap:.1f} point gap</b> "
        f"signals a critical transition challenge that peer mentorship can directly address.</div></div>",
        unsafe_allow_html=True
    )

# ── SURVEY PARTICIPATION ──────────────────────────────────────────────────────
elif page == "📋 Survey Participation":
    st.markdown('<div class="section-header">Survey Participation Tracking</div>',
                unsafe_allow_html=True)
    overall = float(fdf["survey_completed"].mean() * 100)
    best = survey_df.loc[survey_df["participation_pct"].idxmax()]
    worst = survey_df.loc[survey_df["participation_pct"].idxmin()]

    c1, c2, c3 = st.columns(3)
    with c1:
        dc = "delta-up" if overall >= 75 else "delta-down"
        label = "✓ Above" if overall >= 75 else "↓ Below"
        st.markdown(
            f'<div class="metric-card"><div class="label">Overall Rate</div>'
            f'<div class="value">{overall:.0f}%</div>'
            f'<div class="delta {dc}">{label} 75% target</div></div>',
            unsafe_allow_html=True
        )
    with c2:
        st.markdown(
            f'<div class="metric-card"><div class="label">Best Program</div>'
            f'<div class="value">{best["program"]}</div>'
            f'<div class="delta delta-up">↑ {best["participation_pct"]}%</div></div>',
            unsafe_allow_html=True
        )
    with c3:
        st.markdown(
            f'<div class="metric-card"><div class="label">Needs Attention</div>'
            f'<div class="value">{worst["program"]}</div>'
            f'<div class="delta delta-down">↓ {worst["participation_pct"]}%</div></div>',
            unsafe_allow_html=True
        )

    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        colors = [
            CMU_RED if v < 60 else "#f39c12" if v < 75 else "#2ecc71"
            for v in survey_df["participation_pct"]
        ]
        fig = go.Figure(go.Bar(
            x=survey_df["program"], y=survey_df["participation_pct"],
            marker_color=colors,
            text=[f"{v}%" for v in survey_df["participation_pct"]],
            textposition="outside",
            textfont={"color": "#1a1a1a"}
        ))
        fig.add_hline(y=75, line_dash="dash", line_color="#888",
                      annotation_text="75% Target", annotation_position="right")
        fig.update_layout(height=350, yaxis_range=[0, 100])
        cmu_style(fig, "Survey Participation by Program")
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        ns = fdf.groupby("nationality").agg(p=("survey_completed", "mean")).reset_index()
        ns["p"] = (ns["p"] * 100).round(1)
        fig = px.pie(
            ns, values="p", names="nationality",
            color_discrete_sequence=CMU_COLORS,
            title="Participation by Nationality"
        )
        fig.update_traces(textposition="inside", textinfo="percent+label")
        fig.update_layout(height=350, showlegend=False)
        cmu_style(fig)
        st.plotly_chart(fig, use_container_width=True)

    st.markdown('<div class="section-header">💡 Participation Improvement Strategies</div>',
                unsafe_allow_html=True)
    strategies = [
        ("Program WhatsApp Groups",
         "Deploy survey links via WhatsApp — peer sharing increases response rates 30-40% vs email."),
        ("Prize Draw Incentive",
         "$50 CMU bookstore gift card draw per program per semester — meaningful incentive without biasing responses."),
        ("Peer Ambassador Network",
         "2-3 ambassadors per program for personal reminders — peer nudges are 3x more effective than institutional emails."),
        ("Micro-Survey Format",
         "Max 5 questions — completion rates drop 40% for surveys exceeding 10 minutes."),
    ]
    c1, c2 = st.columns(2)
    for i, (t, d) in enumerate(strategies):
        with (c1 if i % 2 == 0 else c2):
            st.markdown(
                f"<div style='background:white;border-radius:10px;padding:1rem 1.2rem;"
                f"box-shadow:0 2px 8px rgba(0,0,0,0.06);margin-bottom:0.8rem;"
                f"border-left:3px solid #C41230'>"
                f"<div style='font-weight:700;color:#1a1a1a;font-size:0.9rem'>✦ {t}</div>"
                f"<div style='color:#666;font-size:0.83rem;margin-top:0.3rem;line-height:1.5'>{d}</div>"
                f"</div>",
                unsafe_allow_html=True
            )

# ── RESOURCE REACH ────────────────────────────────────────────────────────────
elif page == "🏥 Resource Reach":
    st.markdown(
        '<div class="section-header">Resource Utilization — Are Students Getting Support?</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        "<div style='background:#f8f9fa;border-radius:10px;padding:1rem 1.2rem;margin-bottom:1rem;"
        "border-left:4px solid #C41230;font-size:0.88rem;color:#444;line-height:1.6'>"
        "Tracking whether CaPS counseling, academic advising, Be Well newsletter, and emergency "
        "support are reaching students who need them most. Low usage among high-anxiety groups "
        "signals an outreach gap, not a resource gap.</div>",
        unsafe_allow_html=True
    )
    c1, c2 = st.columns(2)
    with c1:
        avg_res = resource_df.groupby("resource")["usage_pct"].mean().reset_index()
        fig = px.bar(
            avg_res, x="usage_pct", y="resource", orientation="h", color="usage_pct",
            color_continuous_scale=[[0, CMU_RED], [0.5, "#f39c12"], [1, "#2ecc71"]],
            title="Average Resource Usage (%)"
        )
        fig.update_layout(height=380, coloraxis_showscale=False)
        cmu_style(fig)
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        pivot = resource_df.pivot(index="program", columns="resource", values="usage_pct")
        fig = px.imshow(
            pivot,
            color_continuous_scale=[[0, "#fff5f5"], [0.5, "#E8889A"], [1, CMU_RED]],
            title="Resource Heatmap — Program x Resource",
            aspect="auto"
        )
        fig.update_layout(height=380)
        cmu_style(fig)
        st.plotly_chart(fig, use_container_width=True)

    caps = float(resource_df[resource_df["resource"] == "CaPS Counseling"]["usage_pct"].mean())
    ha_pct = float((fdf["anxiety_level"] > 70).mean() * 100)
    st.markdown(
        f"<div style='background:linear-gradient(135deg,#fff5f5,#fff);border-radius:12px;"
        f"padding:1.5rem;border:1px solid #ffcccc;margin-top:0.5rem'>"
        f"<div style='font-family:Playfair Display,serif;font-size:1.1rem;font-weight:700;"
        f"color:#C41230;margin-bottom:0.5rem'>🔍 CaPS Utilization Gap</div>"
        f"<div style='color:#444;font-size:0.92rem;line-height:1.7'>"
        f"<b>{ha_pct:.0f}%</b> of students report anxiety above 70/100, yet CaPS utilization "
        f"averages only <b>{caps:.0f}%</b>. This <b>{ha_pct - caps:.0f} point gap</b> signals "
        f"students in distress are not accessing available support.</div></div>",
        unsafe_allow_html=True
    )

# ── RECOMMENDATIONS ───────────────────────────────────────────────────────────
elif page == "💡 Recommendations":
    st.markdown(
        '<div class="section-header">Prioritized Recommendations for Dr. Basma</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        "<div style='background:#f8f9fa;border-radius:10px;padding:1rem 1.2rem;margin-bottom:1rem;"
        "border-left:4px solid #C41230;font-size:0.88rem;color:#444;line-height:1.6'>"
        "Each recommendation scored by <b>Impact</b> (effect on student experience), "
        "<b>Feasibility</b> (within 5-7hrs/week), and <b>Urgency</b> "
        "(how immediately needed) — out of 10.</div>",
        unsafe_allow_html=True
    )
    recs = [
        {
            "p": "HIGH",
            "title": "Launch Targeted Outreach to International Year 1 Students",
            "desc": "International Year 1 students show anxiety 12+ points above domestic peers. Deploy peer ambassadors and buddy program before Week 3.",
            "impact": 9, "feasibility": 8, "urgency": 10,
            "pillar": "Belonging", "status": "Immediate Action Required", "sc": "#e74c3c",
        },
        {
            "p": "HIGH",
            "title": "Increase CaPS Awareness Campaign",
            "desc": "30%+ students report high anxiety but CaPS utilization remains low. Targeted awareness campaign through program channels within 2 weeks.",
            "impact": 9, "feasibility": 9, "urgency": 9,
            "pillar": "Thriving", "status": "Immediate Action Required", "sc": "#e74c3c",
        },
        {
            "p": "MEDIUM",
            "title": "Redesign Survey Participation Strategy",
            "desc": "Overall participation at 62% — below 75% target. Implement WhatsApp deployment and prize draw for next survey cycle.",
            "impact": 7, "feasibility": 9, "urgency": 7,
            "pillar": "All Pillars", "status": "Plan by Next Cycle", "sc": "#f39c12",
        },
        {
            "p": "MEDIUM",
            "title": "Launch Cross-Program Connection Series",
            "desc": "Low cross-program belonging scores suggest siloed communities. Monthly 15-20 person professional interest mixers — MSPPM + MSHCA first.",
            "impact": 8, "feasibility": 7, "urgency": 6,
            "pillar": "Growing", "status": "Plan by Next Cycle", "sc": "#f39c12",
        },
        {
            "p": "LOW",
            "title": "Establish Peer Mentorship Program",
            "desc": "Structured near-peer mentorship pairing incoming with Year 2 students. Priority: international students. Based on Princeton GradFUTURES model.",
            "impact": 9, "feasibility": 6, "urgency": 5,
            "pillar": "Leading", "status": "Plan for Fall 2026", "sc": "#2ecc71",
        },
    ]
    for rec in recs:
        pc = "#e74c3c" if rec["p"] == "HIGH" else "#f39c12" if rec["p"] == "MEDIUM" else "#2ecc71"
        c1, c2 = st.columns([3, 1])
        with c1:
            st.markdown(f"""
            <div style='background:white;border-radius:10px;padding:1rem 1.2rem;
                        box-shadow:0 2px 8px rgba(0,0,0,0.06);margin-bottom:0.8rem;
                        border-top:3px solid {pc}'>
                <div style='font-weight:700;color:#1a1a1a;font-size:0.95rem'>
                    <span style='color:{pc};font-size:0.75rem;font-weight:800;
                                 text-transform:uppercase;letter-spacing:1px'>{rec['p']}</span>
                    &nbsp;·&nbsp; {rec['title']}
                </div>
                <div style='color:#555;font-size:0.85rem;margin-top:0.4rem;line-height:1.5'>
                    {rec['desc']}
                </div>
                <div style='font-size:0.78rem;color:#888;margin-top:0.5rem'>
                    <span class='pill pill-gray'>Pillar: {rec['pillar']}</span>
                    <span style='color:{rec["sc"]};font-weight:600'>● {rec['status']}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
        with c2:
            fig = go.Figure(go.Scatterpolar(
                r=[rec["impact"], rec["feasibility"], rec["urgency"], rec["impact"]],
                theta=["Impact", "Feasibility", "Urgency", "Impact"],
                fill="toself",
                fillcolor="rgba(196,18,48,0.2)",
                line={"color": CMU_RED, "width": 2},
            ))
            fig.update_layout(
                polar={
                    "radialaxis": {"visible": True, "range": [0, 10],
                                   "tickfont": {"size": 7, "color": "#1a1a1a"}},
                    "angularaxis": {"tickfont": {"color": "#1a1a1a"}},
                },
                height=160,
                margin={"l": 20, "r": 20, "t": 20, "b": 20},
                paper_bgcolor="white",
                font={"color": "#1a1a1a"},
                showlegend=False,
            )
            st.plotly_chart(fig, use_container_width=True)

# ── FOOTER ────────────────────────────────────────────────────────────────────
st.markdown(
    "<div class='footer'>Heinz College SEE Dashboard · Carnegie Mellon University · "
    "Built for Dr. Dareen Basma &amp; Annie Julian<br></div>",
    unsafe_allow_html=True
)