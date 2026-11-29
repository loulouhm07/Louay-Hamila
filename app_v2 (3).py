import os
import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
import plotly.graph_objects as go

# -----------------------------------------------------------------------------
# PAGE CONFIGURATION
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="SmartPulse | Traffic Intelligence Platform",
    page_icon="🚦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------------------------------------------------------
# CUSTOM STYLING (REFINED EXECUTIVE DARK NAVY — HIGH READABILITY & POLISH)
# -----------------------------------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

.stApp {
    background-color: #131c31;
    color: #f8fafc;
}

/* Sidebar styling */
[data-testid="stSidebar"] {
    background-color: #19253f;
    border-right: 1px solid #2e4066;
}

[data-testid="stSidebar"] * {
    color: #f1f5f9 !important;
}

[data-testid="stSidebar"] .stCaption, [data-testid="stSidebar"] small {
    color: #cbd5e1 !important;
}

[data-testid="stSidebar"] .stRadio > label {
    font-size: 0.78rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.08em;
    color: #7dd3fc !important;
    text-transform: uppercase;
}

[data-testid="stSidebar"] div[role="radiogroup"] > label {
    background-color: #1e2d4d;
    padding: 0.65rem 0.9rem;
    border-radius: 8px;
    margin-bottom: 0.35rem;
    border: 1px solid #2e4066;
    transition: background-color 0.15s ease, border-color 0.15s ease;
}

[data-testid="stSidebar"] div[role="radiogroup"] > label:hover {
    background-color: #263961;
    border-color: #38bdf8;
}

/* Main container spacing */
.block-container {
    padding-top: 1.65rem;
    padding-bottom: 3rem;
    max-width: 1320px;
}

/* Force crisp, readable labels on all Streamlit inputs */
label, .stMarkdown p, .stNumberInput label, .stSlider label, .stSelectbox label {
    color: #e2e8f0 !important;
}

/* Dark theme styling for Streamlit inputs (number_input, selectbox) */
div[data-baseweb="input"] > div,
div[data-baseweb="select"] > div {
    background-color: #1e293b !important;
    border: 1px solid #3b4f75 !important;
    color: #f8fafc !important;
    border-radius: 8px !important;
}

div[data-baseweb="input"] input,
div[data-baseweb="select"] span {
    color: #f8fafc !important;
}

/* Dark theme styling for st.info / st.success / st.warning / st.error alerts */
div[data-testid="stAlert"] {
    background-color: #1e293b !important;
    border: 1px solid #3b4f75 !important;
    color: #f8fafc !important;
    border-radius: 10px !important;
}

div[data-testid="stAlert"] p {
    color: #f8fafc !important;
}

/* Custom Header Banner */
.hero-header {
    background: linear-gradient(135deg, #1b2845 0%, #24365c 100%);
    border: 1px solid #334873;
    border-left: 5px solid #38bdf8;
    border-radius: 12px;
    padding: 1.35rem 1.75rem;
    margin-bottom: 1.4rem;
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.2);
}

.hero-top-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 0.75rem;
}

.hero-title {
    font-size: 1.8rem;
    font-weight: 700;
    color: #ffffff;
    margin: 0;
    letter-spacing: -0.02em;
}

.hero-subtitle {
    font-size: 0.85rem;
    font-weight: 600;
    color: #7dd3fc;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-top: 0.25rem;
    margin-bottom: 0;
}

.hero-pill {
    background-color: rgba(56, 189, 248, 0.14);
    border: 1px solid rgba(56, 189, 248, 0.35);
    color: #bae6fd;
    font-size: 0.78rem;
    font-weight: 600;
    padding: 0.35rem 0.75rem;
    border-radius: 999px;
}

/* Metric / KPI Cards */
div[data-testid="stMetric"] {
    background: linear-gradient(180deg, #1d2b48 0%, #17233b 100%);
    padding: 1.25rem 1.35rem;
    border-radius: 12px;
    border: 1px solid #31456e;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.18);
}

div[data-testid="stMetric"] label {
    color: #cbd5e1 !important;
    font-size: 0.82rem !important;
    font-weight: 600 !important;
    text-transform: uppercase;
    letter-spacing: 0.04em;
}

div[data-testid="stMetric"] [data-testid="stMetricValue"] {
    color: #ffffff !important;
    font-size: 1.75rem !important;
    font-weight: 700 !important;
}

/* Info / Content Cards */
.dashboard-card {
    background-color: #1b2845;
    border: 1px solid #31456e;
    border-radius: 12px;
    padding: 1.35rem 1.6rem;
    margin-bottom: 1rem;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.dashboard-card h4 {
    color: #ffffff;
    margin-top: 0;
    margin-bottom: 0.6rem;
    font-size: 1.05rem;
    font-weight: 600;
}

.dashboard-card p, .dashboard-card li {
    color: #e2e8f0;
    font-size: 0.94rem;
    line-height: 1.6;
}

.badge-accent {
    display: inline-block;
    background-color: rgba(56, 189, 248, 0.18);
    color: #7dd3fc;
    border: 1px solid rgba(56, 189, 248, 0.4);
    padding: 0.25rem 0.7rem;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 600;
    margin-right: 0.4rem;
    margin-bottom: 0.4rem;
}

/* Primary Button */
.stButton > button[kind="primary"] {
    background: linear-gradient(90deg, #0ea5e9 0%, #2563eb 100%);
    color: #ffffff !important;
    border: none;
    border-radius: 8px;
    padding: 0.65rem 1.5rem;
    font-weight: 600;
    letter-spacing: 0.02em;
    width: 100%;
    box-shadow: 0 4px 12px rgba(14, 165, 233, 0.3);
}

.stButton > button[kind="primary"]:hover {
    background: linear-gradient(90deg, #0284c7 0%, #1d4ed8 100%);
}

/* Secondary / Preset Buttons */
.stButton > button:not([kind="primary"]) {
    background-color: #1e2d4d;
    color: #e2e8f0 !important;
    border: 1px solid #3b4f75;
    border-radius: 8px;
    font-weight: 500;
}

.stButton > button:not([kind="primary"]):hover {
    background-color: #263961;
    border-color: #38bdf8;
    color: #ffffff !important;
}

/* Expander styling */
div[data-testid="stExpander"] {
    background-color: #1b2845;
    border: 1px solid #31456e;
    border-radius: 10px;
}

/* Section Headers */
.section-title {
    font-size: 1.4rem;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 0.25rem;
}

.section-desc {
    font-size: 0.95rem;
    color: #cbd5e1;
    margin-bottom: 1.25rem;
}

/* Presentation Footer */
.app-footer {
    margin-top: 2.5rem;
    padding-top: 1rem;
    border-top: 1px solid #2e4066;
    display: flex;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.5rem;
    color: #94a3b8;
    font-size: 0.82rem;
}

hr {
    border-color: #2e4066;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# DATA & MODEL LOADERS WITH ERROR HANDLING
# -----------------------------------------------------------------------------
MODEL_PATH = "smartpulse_model.pkl"
DATA_PATH = "smartpulse_data.csv"

@st.cache_resource
def load_model():
    if not os.path.exists(MODEL_PATH):
        return None, f"Required model file '{MODEL_PATH}' was not found in the application directory."
    try:
        loaded_model = joblib.load(MODEL_PATH)
        return loaded_model, None
    except Exception as exc:
        return None, f"Failed to load '{MODEL_PATH}': {exc}"

@st.cache_data
def load_data():
    if not os.path.exists(DATA_PATH):
        return None, f"Required dataset file '{DATA_PATH}' was not found in the application directory."
    try:
        df = pd.read_csv(DATA_PATH)
        return df, None
    except Exception as exc:
        return None, f"Failed to read '{DATA_PATH}': {exc}"

model, model_error = load_model()
df_data, data_error = load_data()

# -----------------------------------------------------------------------------
# CHART STYLING HELPER
# -----------------------------------------------------------------------------
def apply_chart_theme(fig, xaxis_title="", yaxis_title=""):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#1b2845",
        plot_bgcolor="#162138",
        font=dict(family="Inter, sans-serif", color="#f1f5f9", size=12),
        title=dict(font=dict(size=16, color="#ffffff"), x=0.02, y=0.95),
        xaxis=dict(
            title=xaxis_title,
            gridcolor="#2c3e63",
            zerolinecolor="#2c3e63",
            tickfont=dict(color="#cbd5e1")
        ),
        yaxis=dict(
            title=yaxis_title,
            gridcolor="#2c3e63",
            zerolinecolor="#2c3e63",
            tickfont=dict(color="#cbd5e1")
        ),
        margin=dict(l=40, r=24, t=55, b=40),
        hovermode="x unified"
    )
    return fig

# -----------------------------------------------------------------------------
# SIDEBAR NAVIGATION
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown("### 🚦 SmartPulse")
    st.caption("AI Traffic Intelligence System")
    st.divider()

    nav_options = {
        "📊  Overview": "Overview",
        "🤖  AI Prediction": "AI Prediction",
        "📈  Data Analytics": "Data Analytics",
        "🎯  Model Evaluation": "Model Evaluation",
        "ℹ️  About": "About"
    }

    selected_label = st.radio("NAVIGATION", list(nav_options.keys()))
    page = nav_options[selected_label]

    st.divider()
    st.markdown("**System Status**")
    if model is not None:
        st.caption("🟢 Random Forest Model: Loaded")
    else:
        st.caption("🔴 Random Forest Model: Missing")

    if df_data is not None:
        st.caption(f"🟢 Dataset: {len(df_data):,} records")
    else:
        st.caption("🔴 Dataset: Missing")

    st.divider()
    st.caption("SMARTPULSE V2 • PRESENTATION EDITION")

# -----------------------------------------------------------------------------
# TOP HEADER BANNER
# -----------------------------------------------------------------------------
st.markdown(f"""
<div class="hero-header">
    <div class="hero-top-row">
        <div>
            <p class="hero-title">🚦 SmartPulse</p>
            <p class="hero-subtitle">AI-Powered Traffic Intelligence Platform</p>
        </div>
        <div class="hero-pill">Active Module: {page}</div>
    </div>
</div>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# PAGE 1: OVERVIEW
# -----------------------------------------------------------------------------
if page == "Overview":
    st.markdown('<div class="section-title">Traffic Intelligence Overview</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-desc">Executive summary of historical traffic volume metrics and predictive capabilities.</div>', unsafe_allow_html=True)

    if data_error:
        st.error(data_error)
        st.info("Showing verified baseline benchmark figures while dataset file is unavailable.")
        total_obs_str = "48,187"
        avg_traffic_str = "3,260"
        max_traffic_str = "7,280"
        peak_hour_str = "16:00"
    else:
        total_obs_str = f"{len(df_data):,}"
        avg_traffic_str = f"{df_data['traffic_volume'].mean():,.0f}"
        max_traffic_str = f"{df_data['traffic_volume'].max():,.0f}"
        peak_hr = int(df_data.groupby("hour")["traffic_volume"].mean().idxmax())
        peak_hour_str = f"{peak_hr:02d}:00"

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Observations", total_obs_str)
    c2.metric("Average Traffic (veh/hr)", avg_traffic_str)
    c3.metric("Maximum Traffic (veh/hr)", max_traffic_str)
    c4.metric("Peak Hour", peak_hour_str)

    st.markdown("<br>", unsafe_allow_html=True)

    col_left, col_right = st.columns([1.35, 1])

    with col_left:
        st.markdown("""
        <div class="dashboard-card">
            <h4>Platform Purpose & Architecture</h4>
            <p>
                SmartPulse combines historical metropolitan interstate traffic records with a trained
                <strong>Random Forest Regressor</strong> to model hourly traffic congestion patterns.
                By analyzing meteorological conditions alongside temporal indicators, the platform
                delivers reliable volume estimates to support transportation planning and mobility analysis.
            </p>
            <div>
                <span class="badge-accent">Random Forest ML</span>
                <span class="badge-accent">48,187 Historical Records</span>
                <span class="badge-accent">8 Engineered Features</span>
                <span class="badge-accent">92.70% R² Accuracy</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col_right:
        st.markdown("""
        <div class="dashboard-card">
            <h4>Core Modules</h4>
            <ul>
                <li><strong>AI Prediction:</strong> Interactive scenario simulator powered by <code>smartpulse_model.pkl</code>.</li>
                <li><strong>Data Analytics:</strong> Multi-dimensional visual breakdown across hours, days, and weather states.</li>
                <li><strong>Model Evaluation:</strong> Verified validation metrics (R², MAE, RMSE) on 9,638 test samples.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    if df_data is not None and "hour" in df_data.columns and "traffic_volume" in df_data.columns:
        hourly_overview = df_data.groupby("hour")["traffic_volume"].mean().reset_index()
        fig_ov = px.area(
            hourly_overview,
            x="hour",
            y="traffic_volume",
            title="24-Hour Average Traffic Volume Profile"
        )
        fig_ov.update_traces(
            line=dict(color="#38bdf8", width=3),
            fillcolor="rgba(56, 189, 248, 0.2)"
        )
        fig_ov.update_xaxes(dtick=2)
        apply_chart_theme(fig_ov, xaxis_title="Hour of Day (0–23)", yaxis_title="Average Vehicles / Hour")
        st.plotly_chart(fig_ov, use_container_width=True)

# -----------------------------------------------------------------------------
# PAGE 2: AI PREDICTION
# -----------------------------------------------------------------------------
elif page == "AI Prediction":
    st.markdown('<div class="section-title">AI Traffic Volume Prediction</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-desc">Configure weather and temporal parameters to generate an hourly traffic volume estimate.</div>', unsafe_allow_html=True)

    if model_error:
        st.error(model_error)
        st.stop()

    # Initialize session state defaults for scenario presets
    if "pred_temp" not in st.session_state:
        st.session_state["pred_temp"] = 290.0
    if "pred_rain" not in st.session_state:
        st.session_state["pred_rain"] = 0.0
    if "pred_snow" not in st.session_state:
        st.session_state["pred_snow"] = 0.0
    if "pred_clouds" not in st.session_state:
        st.session_state["pred_clouds"] = 40
    if "pred_hour" not in st.session_state:
        st.session_state["pred_hour"] = 16
    if "pred_day" not in st.session_state:
        st.session_state["pred_day"] = 0
    if "pred_month" not in st.session_state:
        st.session_state["pred_month"] = 11

    st.caption("Quick Presentation Scenarios:")
    p_col1, p_col2, p_col3 = st.columns(3)
    with p_col1:
        if st.button("🏢 Weekday Afternoon Rush (16:00)", use_container_width=True):
            st.session_state.update({
                "pred_temp": 290.0, "pred_rain": 0.0, "pred_snow": 0.0,
                "pred_clouds": 40, "pred_hour": 16, "pred_day": 0, "pred_month": 11
            })
    with p_col2:
        if st.button("🌙 Late Night Clear (03:00)", use_container_width=True):
            st.session_state.update({
                "pred_temp": 281.0, "pred_rain": 0.0, "pred_snow": 0.0,
                "pred_clouds": 10, "pred_hour": 3, "pred_day": 2, "pred_month": 6
            })
    with p_col3:
        if st.button("🌧️ Rainy Evening Commute (18:00)", use_container_width=True):
            st.session_state.update({
                "pred_temp": 285.0, "pred_rain": 2.5, "pred_snow": 0.0,
                "pred_clouds": 85, "pred_hour": 18, "pred_day": 4, "pred_month": 10
            })

    st.markdown("<br>", unsafe_allow_html=True)

    col_inputs, col_output = st.columns([1.25, 1], gap="large")

    with col_inputs:
        st.markdown('<div class="dashboard-card"><h4>Scenario Parameters</h4></div>', unsafe_allow_html=True)

        w_col, t_col = st.columns(2)

        with w_col:
            st.markdown("**Weather Conditions**")
            temp = st.number_input(
                "Temperature (Kelvin)",
                min_value=200.0,
                max_value=330.0,
                step=0.5,
                key="pred_temp",
                help="Ambient temperature in Kelvin (e.g., 290 K ≈ 16.85 °C)."
            )
            rain = st.number_input(
                "Rain Volume (mm / 1h)",
                min_value=0.0,
                step=0.5,
                key="pred_rain"
            )
            snow = st.number_input(
                "Snow Volume (mm / 1h)",
                min_value=0.0,
                step=0.5,
                key="pred_snow"
            )
            clouds = st.slider(
                "Cloud Coverage (%)",
                min_value=0,
                max_value=100,
                key="pred_clouds"
            )

        with t_col:
            st.markdown("**Temporal Factors**")
            hour = st.slider(
                "Hour of Day",
                min_value=0,
                max_value=23,
                key="pred_hour"
            )
            day_names = [
                "Monday", "Tuesday", "Wednesday",
                "Thursday", "Friday", "Saturday", "Sunday"
            ]
            day = st.selectbox(
                "Day of Week",
                options=range(7),
                format_func=lambda x: day_names[x],
                key="pred_day"
            )
            month_names = [
                "January", "February", "March", "April",
                "May", "June", "July", "August",
                "September", "October", "November", "December"
            ]
            month = st.selectbox(
                "Month",
                options=range(1, 13),
                format_func=lambda m: f"{m} — {month_names[m - 1]}",
                key="pred_month"
            )
            weekend = 1 if day >= 5 else 0
            st.info(f"Day Classification: **{'Weekend' if weekend == 1 else 'Weekday'}** (`is_weekend = {weekend}`)")

        predict_clicked = st.button("🚦 Predict Traffic Volume", type="primary")

    with col_output:
        st.markdown('<div class="dashboard-card"><h4>Prediction Output</h4></div>', unsafe_allow_html=True)

        # Exact feature order required by the trained Random Forest model
        input_data = pd.DataFrame([{
            "temp": temp,
            "rain_1h": rain,
            "snow_1h": snow,
            "clouds_all": clouds,
            "hour": hour,
            "day_of_week": day,
            "month": month,
            "is_weekend": weekend
        }])

        if predict_clicked or "last_prediction" not in st.session_state:
            try:
                pred_val = float(model.predict(input_data)[0])
                st.session_state["last_prediction"] = pred_val
            except Exception as exc:
                st.error(f"Prediction execution error: {exc}")
                st.stop()

        prediction = st.session_state["last_prediction"]

        st.metric(
            label="Estimated Traffic Volume",
            value=f"{prediction:,.0f} vehicles/hour"
        )

        if prediction < 2500:
            level_label = "Low Traffic"
            bar_color = "#10b981"
            st.success("🟢 **Traffic Level: Low Traffic** (< 2,500 vehicles/hour) — Free-flowing road conditions expected.")
        elif prediction < 4500:
            level_label = "Moderate Traffic"
            bar_color = "#f59e0b"
            st.warning("🟡 **Traffic Level: Moderate Traffic** (2,500 – 4,499 vehicles/hour) — Steady commuter flow.")
        else:
            level_label = "High Traffic"
            bar_color = "#ef4444"
            st.error("🔴 **Traffic Level: High Traffic** (≥ 4,500 vehicles/hour) — Heavy congestion expected.")

        # Clean Gauge Visualization
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=prediction,
            number={"suffix": " veh/h", "font": {"size": 26, "color": "#ffffff"}},
            title={"text": f"Congestion Intensity ({level_label})", "font": {"size": 14, "color": "#cbd5e1"}},
            gauge={
                "axis": {"range": [0, 7500], "tickcolor": "#94a3b8", "tickfont": {"color": "#cbd5e1"}},
                "bar": {"color": bar_color},
                "bgcolor": "#162138",
                "borderwidth": 1,
                "bordercolor": "#31456e",
                "steps": [
                    {"range": [0, 2500], "color": "rgba(16, 185, 129, 0.22)"},
                    {"range": [2500, 4500], "color": "rgba(245, 158, 11, 0.22)"},
                    {"range": [4500, 7500], "color": "rgba(239, 68, 68, 0.22)"}
                ]
            }
        ))
        fig_gauge.update_layout(
            paper_bgcolor="#1b2845",
            font=dict(family="Inter, sans-serif", color="#ffffff"),
            height=260,
            margin=dict(l=25, r=25, t=45, b=15)
        )
        st.plotly_chart(fig_gauge, use_container_width=True)

        with st.expander("View Model Input Feature Vector"):
            st.dataframe(input_data, use_container_width=True, hide_index=True)

        st.caption("Note: Prediction reflects historical-data-based Random Forest estimation, not live sensor telemetry.")

# -----------------------------------------------------------------------------
# PAGE 3: DATA ANALYTICS
# -----------------------------------------------------------------------------
elif page == "Data Analytics":
    st.markdown('<div class="section-title">Historical Traffic Data Analytics</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-desc">Interactive exploratory analysis computed directly from <code>smartpulse_data.csv</code>.</div>', unsafe_allow_html=True)

    if data_error:
        st.error(data_error)
        st.stop()

    k1, k2, k3 = st.columns(3)
    k1.metric("Dataset Observations", f"{len(df_data):,}")
    k2.metric("Mean Hourly Volume", f"{df_data['traffic_volume'].mean():,.0f} veh/hr")
    k3.metric("Median Hourly Volume", f"{df_data['traffic_volume'].median():,.0f} veh/hr")

    st.markdown("<br>", unsafe_allow_html=True)

    # Chart 1: Traffic Volume by Hour
    hourly = df_data.groupby("hour")["traffic_volume"].mean().reset_index()
    fig1 = px.line(
        hourly,
        x="hour",
        y="traffic_volume",
        markers=True,
        title="Average Traffic Volume by Hour of Day"
    )
    fig1.update_traces(
        line=dict(color="#38bdf8", width=3),
        marker=dict(size=7, color="#0ea5e9", line=dict(width=1.5, color="#ffffff"))
    )
    fig1.update_xaxes(dtick=1)
    apply_chart_theme(fig1, xaxis_title="Hour of Day (0–23)", yaxis_title="Average Vehicles / Hour")
    st.plotly_chart(fig1, use_container_width=True)

    col_day, col_weather = st.columns(2)

    # Chart 2: Traffic Volume by Day of Week
    with col_day:
        days = [
            "Monday", "Tuesday", "Wednesday",
            "Thursday", "Friday", "Saturday", "Sunday"
        ]
        daily = df_data.groupby("day_of_week")["traffic_volume"].mean().reset_index()
        daily["day"] = daily["day_of_week"].map(lambda x: days[int(x)])
        daily["day_type"] = daily["day_of_week"].map(lambda x: "Weekend" if int(x) >= 5 else "Weekday")

        fig2 = px.bar(
            daily,
            x="day",
            y="traffic_volume",
            color="day_type",
            color_discrete_map={"Weekday": "#38bdf8", "Weekend": "#818cf8"},
            title="Average Traffic Volume by Day of Week"
        )
        fig2.update_layout(legend_title_text="Period")
        apply_chart_theme(fig2, xaxis_title="Day of Week", yaxis_title="Average Vehicles / Hour")
        st.plotly_chart(fig2, use_container_width=True)

    # Chart 3: Traffic Volume by Weather Conditions
    with col_weather:
        if "weather_main" in df_data.columns:
            weather = (
                df_data.groupby("weather_main")["traffic_volume"]
                .mean()
                .reset_index()
                .sort_values("traffic_volume", ascending=False)
            )
            fig3 = px.bar(
                weather,
                x="weather_main",
                y="traffic_volume",
                title="Average Traffic Volume by Weather Condition"
            )
            fig3.update_traces(marker_color="#0ea5e9")
            apply_chart_theme(fig3, xaxis_title="Weather Condition", yaxis_title="Average Vehicles / Hour")
            st.plotly_chart(fig3, use_container_width=True)
        else:
            st.warning("Column 'weather_main' is not present in the dataset.")

# -----------------------------------------------------------------------------
# PAGE 4: MODEL EVALUATION
# -----------------------------------------------------------------------------
elif page == "Model Evaluation":
    st.markdown('<div class="section-title">Machine Learning Model Evaluation</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-desc">Hold-out validation performance of the trained Random Forest Regressor.</div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    c1.metric("R² Score (Variance Explained)", "92.70%")
    c2.metric("Mean Absolute Error (MAE)", "294.98")
    c3.metric("Root Mean Squared Error (RMSE)", "531.65")

    st.markdown("<br>", unsafe_allow_html=True)

    col_eval_1, col_eval_2 = st.columns(2)

    with col_eval_1:
        st.markdown("""
        <div class="dashboard-card">
            <h4>Validation Protocol</h4>
            <ul>
                <li><strong>Algorithm:</strong> Random Forest Regressor (<code>scikit-learn</code>)</li>
                <li><strong>Evaluation Split:</strong> 9,638 chronological test observations</li>
                <li><strong>Input Feature Vector (8 features):</strong> <code>temp</code>, <code>rain_1h</code>, <code>snow_1h</code>, <code>clouds_all</code>, <code>hour</code>, <code>day_of_week</code>, <code>month</code>, <code>is_weekend</code></li>
                <li><strong>Target Variable:</strong> Hourly interstate traffic volume (vehicles/hour)</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col_eval_2:
        st.markdown("""
        <div class="dashboard-card">
            <h4>Metric Interpretation</h4>
            <ul>
                <li><strong>R² = 92.70%:</strong> The model accounts for 92.70% of total variance in unseen chronological traffic volume.</li>
                <li><strong>MAE = 294.98 vehicles/hr:</strong> Average absolute deviation between predicted and observed hourly vehicle counts.</li>
                <li><strong>RMSE = 531.65 vehicles/hr:</strong> Penalizes larger peak-hour residuals while maintaining strong predictive stability.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    # Feature Importances from the actual loaded Random Forest model (if available)
    if model is not None and hasattr(model, "feature_importances_"):
        feature_names = [
            "temp", "rain_1h", "snow_1h", "clouds_all",
            "hour", "day_of_week", "month", "is_weekend"
        ]
        if len(model.feature_importances_) == len(feature_names):
            fi_df = pd.DataFrame({
                "Feature": feature_names,
                "Importance": model.feature_importances_
            }).sort_values("Importance", ascending=True)

            fig_fi = px.bar(
                fi_df,
                x="Importance",
                y="Feature",
                orientation="h",
                title="Trained Random Forest Feature Importances"
            )
            fig_fi.update_traces(marker_color="#38bdf8")
            apply_chart_theme(fig_fi, xaxis_title="Relative Gini Importance", yaxis_title="Model Feature")
            st.plotly_chart(fig_fi, use_container_width=True)

# -----------------------------------------------------------------------------
# PAGE 5: ABOUT
# -----------------------------------------------------------------------------
elif page == "About":
    st.markdown('<div class="section-title">About SmartPulse</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-desc">Project scope, dataset provenance, methodology, and technical stack.</div>', unsafe_allow_html=True)

    col_a1, col_a2 = st.columns(2)

    with col_a1:
        st.markdown("""
        <div class="dashboard-card">
            <h4>Dataset Source</h4>
            <p>
                Built upon the <strong>Metro Interstate Traffic Volume Dataset (UCI Machine Learning Repository)</strong>,
                comprising 48,187 cleaned hourly observations of westbound I-94 traffic volume between
                Minneapolis and St. Paul, Minnesota, paired with hourly meteorological measurements.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="dashboard-card">
            <h4>Project Objectives</h4>
            <ul>
                <li>Analyze diurnal, weekly, and weather-driven congestion patterns across historical traffic data.</li>
                <li>Provide an interactive, decision-support prediction interface for traffic volume estimation.</li>
                <li>Demonstrate an end-to-end applied Machine Learning pipeline in a production-ready web dashboard.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col_a2:
        st.markdown("""
        <div class="dashboard-card">
            <h4>Methodology</h4>
            <ul>
                <li><strong>Data Preprocessing & Feature Engineering:</strong> Extracted temporal predictors (<code>hour</code>, <code>day_of_week</code>, <code>month</code>, <code>is_weekend</code>) alongside weather features (<code>temp</code>, <code>rain_1h</code>, <code>snow_1h</code>, <code>clouds_all</code>).</li>
                <li><strong>Model Training & Chronological Testing:</strong> Trained a Random Forest Regressor and evaluated generalization on 9,638 chronological test records.</li>
                <li><strong>Interactive Deployment:</strong> Serialized model inference via <code>joblib</code> inside a Streamlit web application.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="dashboard-card">
            <h4>Technologies Used</h4>
            <p>
                <span class="badge-accent">Python</span>
                <span class="badge-accent">Streamlit</span>
                <span class="badge-accent">Scikit-learn (1.6.1)</span>
                <span class="badge-accent">Pandas</span>
                <span class="badge-accent">Joblib</span>
                <span class="badge-accent">Plotly</span>
            </p>
        </div>
        """, unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# PRESENTATION FOOTER
# -----------------------------------------------------------------------------
st.markdown("""
<div class="app-footer">
    <span>SmartPulse • AI-Powered Traffic Intelligence Platform</span>
    <span>Random Forest Regressor • Historical Metro Traffic Analytics</span>
</div>
""", unsafe_allow_html=True)
