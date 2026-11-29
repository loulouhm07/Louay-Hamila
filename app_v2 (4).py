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
# CUSTOM STYLING (NEXORA-INSPIRED EXECUTIVE DARK ANALYTICS THEME)
# -----------------------------------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

.stApp {
    background-color: #0e131f;
    color: #f1f5f9;
}

[data-testid="stSidebar"] {
    background-color: #0a0e17;
    border-right: 1px solid #1e293b;
}

[data-testid="stSidebar"] * {
    color: #e2e8f0 !important;
}

[data-testid="stSidebar"] .stCaption, [data-testid="stSidebar"] small {
    color: #94a3b8 !important;
}

[data-testid="stSidebar"] .stRadio > label {
    font-size: 0.72rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.09em;
    color: #64748b !important;
    text-transform: uppercase;
    margin-bottom: 0.35rem;
}

[data-testid="stSidebar"] div[role="radiogroup"] > label {
    background-color: transparent;
    padding: 0.55rem 0.8rem;
    border-radius: 7px;
    margin-bottom: 0.2rem;
    border: 1px solid transparent;
    transition: all 0.15s ease;
}

[data-testid="stSidebar"] div[role="radiogroup"] > label:hover {
    background-color: #161f33;
    border-color: #27354f;
}

.block-container {
    padding-top: 1.35rem;
    padding-bottom: 2.5rem;
    max-width: 1380px;
}

.top-command-bar {
    background-color: #131a29;
    border: 1px solid #222f47;
    border-radius: 10px;
    padding: 0.85rem 1.35rem;
    margin-bottom: 1.35rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 0.75rem;
}

.brand-group {
    display: flex;
    align-items: center;
    gap: 0.85rem;
}

.brand-mark {
    width: 34px;
    height: 34px;
    border-radius: 8px;
    background: linear-gradient(135deg, #f97316 0%, #ea580c 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1rem;
    font-weight: 700;
    color: #ffffff;
}

.brand-name {
    font-size: 1.15rem;
    font-weight: 700;
    color: #ffffff;
    margin: 0;
    line-height: 1.2;
}

.brand-sub {
    font-size: 0.76rem;
    color: #94a3b8;
    margin: 0;
    letter-spacing: 0.04em;
    text-transform: uppercase;
}

.command-badges {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    flex-wrap: wrap;
}

.pill-amber {
    background-color: rgba(249, 115, 22, 0.14);
    border: 1px solid rgba(249, 115, 22, 0.35);
    color: #fdba74;
    font-size: 0.75rem;
    font-weight: 600;
    padding: 0.28rem 0.7rem;
    border-radius: 6px;
}

.pill-neutral {
    background-color: #1a2438;
    border: 1px solid #2b3b59;
    color: #cbd5e1;
    font-size: 0.75rem;
    font-weight: 500;
    padding: 0.28rem 0.7rem;
    border-radius: 6px;
}

label, .stMarkdown p, .stNumberInput label, .stSlider label, .stSelectbox label {
    color: #e2e8f0 !important;
}

div[data-baseweb="input"] > div,
div[data-baseweb="select"] > div {
    background-color: #161f33 !important;
    border: 1px solid #2a3a58 !important;
    color: #f8fafc !important;
    border-radius: 7px !important;
}

div[data-baseweb="input"] input,
div[data-baseweb="select"] span {
    color: #f8fafc !important;
}

div[data-testid="stAlert"] {
    background-color: #161f33 !important;
    border: 1px solid #2a3a58 !important;
    color: #f8fafc !important;
    border-radius: 8px !important;
}

div[data-testid="stAlert"] p {
    color: #f8fafc !important;
}

div[data-testid="stMetric"] {
    background-color: #131a29;
    padding: 1.05rem 1.2rem;
    border-radius: 10px;
    border: 1px solid #222f47;
    border-top: 2px solid #f97316;
}

div[data-testid="stMetric"] label {
    color: #94a3b8 !important;
    font-size: 0.76rem !important;
    font-weight: 600 !important;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

div[data-testid="stMetric"] [data-testid="stMetricValue"] {
    color: #ffffff !important;
    font-size: 1.65rem !important;
    font-weight: 700 !important;
}

.panel-card {
    background-color: #131a29;
    border: 1px solid #222f47;
    border-radius: 10px;
    padding: 1.2rem 1.35rem;
    margin-bottom: 1rem;
}

.panel-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 0.65rem;
}

.panel-title {
    color: #ffffff;
    margin: 0;
    font-size: 0.98rem;
    font-weight: 600;
}

.panel-tag-ai {
    background-color: rgba(249, 115, 22, 0.16);
    color: #fb923c;
    border: 1px solid rgba(249, 115, 22, 0.35);
    font-size: 0.7rem;
    font-weight: 600;
    padding: 0.15rem 0.55rem;
    border-radius: 4px;
    text-transform: uppercase;
    letter-spacing: 0.04em;
}

.panel-card p, .panel-card li {
    color: #cbd5e1;
    font-size: 0.9rem;
    line-height: 1.55;
}

.metric-chip {
    display: inline-block;
    background-color: #192338;
    color: #e2e8f0;
    border: 1px solid #2b3b59;
    padding: 0.22rem 0.65rem;
    border-radius: 6px;
    font-size: 0.76rem;
    font-weight: 500;
    margin-right: 0.35rem;
    margin-bottom: 0.35rem;
}

.stButton > button[kind="primary"] {
    background: linear-gradient(90deg, #f97316 0%, #ea580c 100%);
    color: #ffffff !important;
    border: none;
    border-radius: 7px;
    padding: 0.6rem 1.25rem;
    font-weight: 600;
    letter-spacing: 0.02em;
    width: 100%;
}

.stButton > button[kind="primary"]:hover {
    background: linear-gradient(90deg, #ea580c 0%, #c2410c 100%);
}

.stButton > button:not([kind="primary"]) {
    background-color: #161f33;
    color: #e2e8f0 !important;
    border: 1px solid #2a3a58;
    border-radius: 7px;
    font-weight: 500;
}

.stButton > button:not([kind="primary"]):hover {
    background-color: #1e2b45;
    border-color: #f97316;
    color: #ffffff !important;
}

div[data-testid="stExpander"] {
    background-color: #131a29;
    border: 1px solid #222f47;
    border-radius: 8px;
}

.page-title {
    font-size: 1.3rem;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 0.2rem;
}

.page-subtitle {
    font-size: 0.88rem;
    color: #94a3b8;
    margin-bottom: 1.15rem;
}

.app-footer {
    margin-top: 2rem;
    padding-top: 0.85rem;
    border-top: 1px solid #1e293b;
    display: flex;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.5rem;
    color: #64748b;
    font-size: 0.78rem;
}

hr {
    border-color: #1e293b;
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
        paper_bgcolor="#131a29",
        plot_bgcolor="#0f1522",
        font=dict(family="Inter, sans-serif", color="#e2e8f0", size=12),
        title=dict(font=dict(size=15, color="#ffffff"), x=0.02, y=0.95),
        xaxis=dict(
            title=xaxis_title,
            gridcolor="#1e293b",
            zerolinecolor="#1e293b",
            tickfont=dict(color="#94a3b8")
        ),
        yaxis=dict(
            title=yaxis_title,
            gridcolor="#1e293b",
            zerolinecolor="#1e293b",
            tickfont=dict(color="#94a3b8")
        ),
        margin=dict(l=40, r=20, t=50, b=38),
        hovermode="x unified"
    )
    return fig

# -----------------------------------------------------------------------------
# SIDEBAR NAVIGATION
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown("### 🚦 SmartPulse AI")
    st.caption("Traffic Intelligence Console")
    st.divider()

    nav_options = {
        "📊  Overview": "Overview",
        "🤖  AI Prediction": "AI Prediction",
        "📈  Data Analytics": "Data Analytics",
        "🎯  Model Evaluation": "Model Evaluation",
        "ℹ️  About": "About"
    }

    selected_label = st.radio("ANALYTICS & ML", list(nav_options.keys()))
    page = nav_options[selected_label]

    st.divider()
    st.caption("SYSTEM TELEMETRY")
    if model is not None:
        st.caption("🟢 Model: Random Forest Ready")
    else:
        st.caption("🔴 Model: Missing")

    if df_data is not None:
        st.caption(f"🟢 Dataset: {len(df_data):,} rows")
    else:
        st.caption("🔴 Dataset: Missing")

    st.divider()
    st.caption("SmartPulse v2.0 • University Edition")

# -----------------------------------------------------------------------------
# TOP COMMAND HEADER
# -----------------------------------------------------------------------------
st.markdown(f"""
<div class="top-command-bar">
    <div class="brand-group">
        <div class="brand-mark">🚦</div>
        <div>
            <p class="brand-name">SmartPulse</p>
            <p class="brand-sub">AI-Powered Traffic Intelligence Platform</p>
        </div>
    </div>
    <div class="command-badges">
        <span class="pill-amber">{page}</span>
        <span class="pill-neutral">Model: Random Forest</span>
        <span class="pill-neutral">R²: 92.70%</span>
    </div>
</div>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# PAGE 1: OVERVIEW
# -----------------------------------------------------------------------------
if page == "Overview":
    st.markdown('<div class="page-title">Executive Traffic Overview</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Key traffic volume benchmarks and hourly interstate flow patterns.</div>', unsafe_allow_html=True)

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
    c2.metric("Average Traffic", f"{avg_traffic_str} /h")
    c3.metric("Maximum Traffic", f"{max_traffic_str} /h")
    c4.metric("Peak Hour", peak_hour_str)

    st.markdown("<br>", unsafe_allow_html=True)

    chart_col, insight_col = st.columns([1.85, 1])

    with chart_col:
        if df_data is not None and "hour" in df_data.columns and "traffic_volume" in df_data.columns:
            hourly_overview = df_data.groupby("hour")["traffic_volume"].mean().reset_index()
            fig_ov = px.line(
                hourly_overview,
                x="hour",
                y="traffic_volume",
                markers=True,
                title="Traffic Volume Over 24-Hour Cycle"
            )
            fig_ov.update_traces(
                line=dict(color="#f97316", width=2.8),
                marker=dict(size=6, color="#fb923c", line=dict(width=1.5, color="#ffffff"))
            )
            fig_ov.update_xaxes(dtick=2)
            apply_chart_theme(fig_ov, xaxis_title="Hour of Day (UTC / Local Dataset)", yaxis_title="Vehicles / Hour")
            st.plotly_chart(fig_ov, use_container_width=True)

    with insight_col:
        st.markdown("""
        <div class="panel-card">
            <div class="panel-header">
                <h4 class="panel-title">ML Intelligence Summary</h4>
                <span class="panel-tag-ai">Random Forest</span>
            </div>
            <p>
                Hourly traffic density peaks during afternoon commuter windows and drops sharply
                overnight. Weather variables (<code>temp</code>, <code>rain_1h</code>, <code>snow_1h</code>,
                <code>clouds_all</code>) combine with calendar features to estimate hourly vehicle flow.
            </p>
            <div>
                <span class="metric-chip">8 Input Features</span>
                <span class="metric-chip">9,638 Test Rows</span>
                <span class="metric-chip">MAE 294.98</span>
                <span class="metric-chip">RMSE 531.65</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="panel-card">
            <div class="panel-header">
                <h4 class="panel-title">Workspace Modules</h4>
            </div>
            <ul>
                <li><strong>AI Prediction:</strong> Simulate weather & time scenarios.</li>
                <li><strong>Data Analytics:</strong> Inspect hour, day & weather trends.</li>
                <li><strong>Model Evaluation:</strong> Review test metrics & feature importance.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# PAGE 2: AI PREDICTION
# -----------------------------------------------------------------------------
elif page == "AI Prediction":
    st.markdown('<div class="page-title">AI Traffic Volume Prediction</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Simulate meteorological and temporal conditions using the trained Random Forest model.</div>', unsafe_allow_html=True)

    if model_error:
        st.error(model_error)
        st.stop()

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

    p_col1, p_col2, p_col3 = st.columns(3)
    with p_col1:
        if st.button("Preset: Peak Hour (16:00)", use_container_width=True):
            st.session_state.update({
                "pred_temp": 290.0, "pred_rain": 0.0, "pred_snow": 0.0,
                "pred_clouds": 40, "pred_hour": 16, "pred_day": 0, "pred_month": 11
            })
    with p_col2:
        if st.button("Preset: Off-Peak Night (03:00)", use_container_width=True):
            st.session_state.update({
                "pred_temp": 281.0, "pred_rain": 0.0, "pred_snow": 0.0,
                "pred_clouds": 10, "pred_hour": 3, "pred_day": 2, "pred_month": 6
            })
    with p_col3:
        if st.button("Preset: Rainy Commute (18:00)", use_container_width=True):
            st.session_state.update({
                "pred_temp": 285.0, "pred_rain": 2.5, "pred_snow": 0.0,
                "pred_clouds": 85, "pred_hour": 18, "pred_day": 4, "pred_month": 10
            })

    st.markdown("<br>", unsafe_allow_html=True)

    col_inputs, col_output = st.columns([1.25, 1], gap="large")

    with col_inputs:
        st.markdown('<div class="panel-card"><h4 class="panel-title">Input Parameters</h4></div>', unsafe_allow_html=True)
        w_col, t_col = st.columns(2)

        with w_col:
            st.markdown("**Weather**")
            temp = st.number_input("Temperature (Kelvin)", min_value=200.0, max_value=330.0, step=0.5, key="pred_temp")
            rain = st.number_input("Rain (mm / 1h)", min_value=0.0, step=0.5, key="pred_rain")
            snow = st.number_input("Snow (mm / 1h)", min_value=0.0, step=0.5, key="pred_snow")
            clouds = st.slider("Cloud Coverage (%)", min_value=0, max_value=100, key="pred_clouds")

        with t_col:
            st.markdown("**Time & Calendar**")
            hour = st.slider("Hour of Day", min_value=0, max_value=23, key="pred_hour")
            day_names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
            day = st.selectbox("Day of Week", options=range(7), format_func=lambda x: day_names[x], key="pred_day")
            month_names = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
            month = st.selectbox("Month", options=range(1, 13), format_func=lambda m: f"{m} — {month_names[m - 1]}", key="pred_month")
            weekend = 1 if day >= 5 else 0
            st.info(f"Day Type: **{'Weekend' if weekend == 1 else 'Weekday'}** (`is_weekend = {weekend}`)")

        predict_clicked = st.button("🚦 Run Traffic Prediction", type="primary")

    with col_output:
        st.markdown('<div class="panel-card"><h4 class="panel-title">Prediction Output</h4></div>', unsafe_allow_html=True)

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

        st.metric(label="Estimated Traffic Volume", value=f"{prediction:,.0f} vehicles/hour")

        if prediction < 2500:
            level_label = "Low Traffic"
            bar_color = "#10b981"
            st.success("🟢 **Traffic Level: Low Traffic** (< 2,500 vehicles/hour)")
        elif prediction < 4500:
            level_label = "Moderate Traffic"
            bar_color = "#f59e0b"
            st.warning("🟡 **Traffic Level: Moderate Traffic** (2,500 – 4,499 vehicles/hour)")
        else:
            level_label = "High Traffic"
            bar_color = "#f97316"
            st.error("🟠 **Traffic Level: High Traffic** (≥ 4,500 vehicles/hour)")

        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=prediction,
            number={"suffix": " veh/h", "font": {"size": 24, "color": "#ffffff"}},
            title={"text": f"Flow Level: {level_label}", "font": {"size": 13, "color": "#94a3b8"}},
            gauge={
                "axis": {"range": [0, 7500], "tickcolor": "#64748b", "tickfont": {"color": "#94a3b8"}},
                "bar": {"color": bar_color},
                "bgcolor": "#0f1522",
                "borderwidth": 1,
                "bordercolor": "#222f47",
                "steps": [
                    {"range": [0, 2500], "color": "rgba(16, 185, 129, 0.16)"},
                    {"range": [2500, 4500], "color": "rgba(245, 158, 11, 0.16)"},
                    {"range": [4500, 7500], "color": "rgba(249, 115, 22, 0.18)"}
                ]
            }
        ))
        fig_gauge.update_layout(
            paper_bgcolor="#131a29",
            font=dict(family="Inter, sans-serif", color="#ffffff"),
            height=250,
            margin=dict(l=20, r=20, t=42, b=10)
        )
        st.plotly_chart(fig_gauge, use_container_width=True)

        with st.expander("Model Input Feature Vector"):
            st.dataframe(input_data, use_container_width=True, hide_index=True)

        st.caption("Historical-data-based Random Forest estimation; not real-time sensor data.")

# -----------------------------------------------------------------------------
# PAGE 3: DATA ANALYTICS
# -----------------------------------------------------------------------------
elif page == "Data Analytics":
    st.markdown('<div class="page-title">Historical Traffic Analytics</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Exploratory breakdown across hour of day, day of week, and weather states.</div>', unsafe_allow_html=True)

    if data_error:
        st.error(data_error)
        st.stop()

    k1, k2, k3 = st.columns(3)
    k1.metric("Dataset Observations", f"{len(df_data):,}")
    k2.metric("Mean Hourly Volume", f"{df_data['traffic_volume'].mean():,.0f} /h")
    k3.metric("Median Hourly Volume", f"{df_data['traffic_volume'].median():,.0f} /h")

    st.markdown("<br>", unsafe_allow_html=True)

    hourly = df_data.groupby("hour")["traffic_volume"].mean().reset_index()
    fig1 = px.line(hourly, x="hour", y="traffic_volume", markers=True, title="Average Traffic Volume by Hour")
    fig1.update_traces(
        line=dict(color="#f97316", width=2.8),
        marker=dict(size=6, color="#fb923c", line=dict(width=1.5, color="#ffffff"))
    )
    fig1.update_xaxes(dtick=1)
    apply_chart_theme(fig1, xaxis_title="Hour of Day", yaxis_title="Average Vehicles / Hour")
    st.plotly_chart(fig1, use_container_width=True)

    col_day, col_weather = st.columns(2)

    with col_day:
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        daily = df_data.groupby("day_of_week")["traffic_volume"].mean().reset_index()
        daily["day"] = daily["day_of_week"].map(lambda x: days[int(x)])
        daily["day_type"] = daily["day_of_week"].map(lambda x: "Weekend" if int(x) >= 5 else "Weekday")

        fig2 = px.bar(
            daily,
            x="day",
            y="traffic_volume",
            color="day_type",
            color_discrete_map={"Weekday": "#f97316", "Weekend": "#38bdf8"},
            title="Average Traffic Volume by Day of Week"
        )
        fig2.update_layout(legend_title_text="Period")
        apply_chart_theme(fig2, xaxis_title="Day of Week", yaxis_title="Average Vehicles / Hour")
        st.plotly_chart(fig2, use_container_width=True)

    with col_weather:
        if "weather_main" in df_data.columns:
            weather = (
                df_data.groupby("weather_main")["traffic_volume"]
                .mean()
                .reset_index()
                .sort_values("traffic_volume", ascending=False)
            )
            fig3 = px.bar(weather, x="weather_main", y="traffic_volume", title="Average Traffic Volume by Weather")
            fig3.update_traces(marker_color="#fb923c")
            apply_chart_theme(fig3, xaxis_title="Weather Condition", yaxis_title="Average Vehicles / Hour")
            st.plotly_chart(fig3, use_container_width=True)
        else:
            st.warning("Column 'weather_main' is not present in the dataset.")

# -----------------------------------------------------------------------------
# PAGE 4: MODEL EVALUATION
# -----------------------------------------------------------------------------
elif page == "Model Evaluation":
    st.markdown('<div class="page-title">Model Evaluation & Diagnostics</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Verified test metrics on 9,638 chronological observations and feature contributions.</div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    c1.metric("R² Score", "92.70%")
    c2.metric("MAE", "294.98")
    c3.metric("RMSE", "531.65")

    st.markdown("<br>", unsafe_allow_html=True)

    col_eval_1, col_eval_2 = st.columns(2)

    with col_eval_1:
        st.markdown("""
        <div class="panel-card">
            <h4 class="panel-title">Validation Setup</h4>
            <ul>
                <li><strong>Estimator:</strong> Random Forest Regressor (<code>scikit-learn</code>)</li>
                <li><strong>Test Set:</strong> 9,638 chronological test observations</li>
                <li><strong>Features:</strong> <code>temp</code>, <code>rain_1h</code>, <code>snow_1h</code>, <code>clouds_all</code>, <code>hour</code>, <code>day_of_week</code>, <code>month</code>, <code>is_weekend</code></li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col_eval_2:
        st.markdown("""
        <div class="panel-card">
            <h4 class="panel-title">Performance Summary</h4>
            <ul>
                <li><strong>R² = 92.70%:</strong> Explains 92.70% of variance in chronological test traffic volume.</li>
                <li><strong>MAE = 294.98:</strong> Mean absolute error across hourly vehicle volume predictions.</li>
                <li><strong>RMSE = 531.65:</strong> Root mean squared error across test observations.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    if model is not None and hasattr(model, "feature_importances_"):
        feature_names = ["temp", "rain_1h", "snow_1h", "clouds_all", "hour", "day_of_week", "month", "is_weekend"]
        if len(model.feature_importances_) == len(feature_names):
            fi_df = pd.DataFrame({
                "Feature": feature_names,
                "Importance": model.feature_importances_
            }).sort_values("Importance", ascending=True)

            fig_fi = px.bar(fi_df, x="Importance", y="Feature", orientation="h", title="Random Forest Feature Importances")
            fig_fi.update_traces(marker_color="#f97316")
            apply_chart_theme(fig_fi, xaxis_title="Feature Importance", yaxis_title="Feature")
            st.plotly_chart(fig_fi, use_container_width=True)

# -----------------------------------------------------------------------------
# PAGE 5: ABOUT
# -----------------------------------------------------------------------------
elif page == "About":
    st.markdown('<div class="page-title">About SmartPulse</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Dataset provenance, project objectives, methodology, and technology stack.</div>', unsafe_allow_html=True)

    col_a1, col_a2 = st.columns(2)

    with col_a1:
        st.markdown("""
        <div class="panel-card">
            <h4 class="panel-title">Dataset Source</h4>
            <p>
                <strong>Metro Interstate Traffic Volume Dataset (UCI Machine Learning Repository)</strong> —
                historical hourly interstate traffic volume paired with weather conditions.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="panel-card">
            <h4 class="panel-title">Project Objectives</h4>
            <ul>
                <li>Analyze hourly, daily, and weather-related traffic patterns.</li>
                <li>Provide an interactive AI prediction interface for hourly traffic volume.</li>
                <li>Present a clean, reproducible ML analytics application.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col_a2:
        st.markdown("""
        <div class="panel-card">
            <h4 class="panel-title">Methodology</h4>
            <ul>
                <li><strong>Feature Engineering:</strong> Weather inputs + temporal features (<code>hour</code>, <code>day_of_week</code>, <code>month</code>, <code>is_weekend</code>).</li>
                <li><strong>Evaluation:</strong> Chronological hold-out test set of 9,638 observations.</li>
                <li><strong>Inference:</strong> Pre-trained Random Forest model loaded via <code>joblib</code>.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="panel-card">
            <h4 class="panel-title">Technologies</h4>
            <div>
                <span class="metric-chip">Python</span>
                <span class="metric-chip">Streamlit</span>
                <span class="metric-chip">Scikit-learn (1.6.1)</span>
                <span class="metric-chip">Pandas</span>
                <span class="metric-chip">Joblib</span>
                <span class="metric-chip">Plotly</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# FOOTER
# -----------------------------------------------------------------------------
st.markdown("""
<div class="app-footer">
    <span>SmartPulse • AI-Powered Traffic Intelligence Platform</span>
    <span>Random Forest Regressor • Metro Interstate Traffic Analytics</span>
</div>
""", unsafe_allow_html=True)
