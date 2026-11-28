
import streamlit as st
import pandas as pd
import joblib
import plotly.express as px

# Load AI Model
model = joblib.load("smartpulse_model.pkl")

# Page Configuration
st.set_page_config(
    page_title="SmartPulse AI",
    page_icon="🚦",
    layout="wide"
)

# Custom Design
st.markdown("""
<style>
.stApp {
    background-color: #0b1120;
    color: white;
}
[data-testid="stMetric"] {
    background-color: #172338;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #263650;
}
h1, h2, h3 {
    color: #38bdf8;
}
</style>
""", unsafe_allow_html=True)

# Header
st.title("🚦 SmartPulse AI")
st.caption("Intelligent Traffic Prediction & Decision Support System")

st.markdown("---")

# Sidebar
st.sidebar.title("⚙️ Prediction Settings")
st.sidebar.write("Configure weather and time conditions.")

temp = st.sidebar.number_input(
    "Temperature (Kelvin)",
    min_value=200.0,
    max_value=330.0,
    value=290.0
)

rain = st.sidebar.number_input(
    "Rain (mm)",
    min_value=0.0,
    max_value=100.0,
    value=0.0
)

snow = st.sidebar.number_input(
    "Snow (mm)",
    min_value=0.0,
    max_value=20.0,
    value=0.0
)

clouds = st.sidebar.slider(
    "Cloud Coverage (%)", 0, 100, 40
)

hour = st.sidebar.slider(
    "Hour", 0, 23, 17
)

day = st.sidebar.selectbox(
    "Day of Week",
    options=list(range(7)),
    format_func=lambda x: [
        "Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday", "Saturday", "Sunday"
    ][x],
    index=4
)

month = st.sidebar.slider(
    "Month", 1, 12, 11
)

weekend = int(day >= 5)

# Prediction
if st.sidebar.button("🚀 Predict Traffic", type="primary"):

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

    prediction = float(model.predict(input_data)[0])

    if prediction < 2500:
        level = "Low"
    elif prediction < 4500:
        level = "Medium"
    else:
        level = "High"

    st.session_state["prediction"] = prediction
    st.session_state["level"] = level

# Dashboard
st.header("📊 Traffic Intelligence Dashboard")

if "prediction" in st.session_state:

    prediction = st.session_state["prediction"]
    level = st.session_state["level"]

    # KPIs
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Predicted Traffic",
        f"{prediction:,.0f}",
        "Vehicles / Hour"
    )

    col2.metric(
        "Traffic Level",
        level
    )

    col3.metric(
        "AI Model",
        "Random Forest",
        "R² = 92.7%"
    )

    st.markdown("---")

    # Prediction Chart
    st.subheader("📈 Traffic Prediction Analysis")

    chart_data = pd.DataFrame({
        "Category": ["Predicted Traffic"],
        "Vehicles per Hour": [prediction]
    })

    fig = px.bar(
        chart_data,
        x="Category",
        y="Vehicles per Hour",
        color="Category",
        template="plotly_dark",
        text_auto=".0f",
        title="Estimated Traffic Volume"
    )

    fig.update_layout(
        showlegend=False,
        paper_bgcolor="#0b1120",
        plot_bgcolor="#172338"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # Traffic Alert
    st.subheader("🚨 Traffic Status")

    if level == "High":
        st.warning(
            "High predicted traffic. "
            "Traffic management attention may be needed."
        )

    elif level == "Medium":
        st.info(
            "Moderate predicted traffic conditions."
        )

    else:
        st.success(
            "Low predicted traffic conditions."
        )

else:
    st.info(
        "👈 Configure the parameters and click "
        "'Predict Traffic' to generate a prediction."
    )

# Footer
st.markdown("---")

st.caption(
    "SmartPulse AI | Machine Learning Traffic Prediction System"
)
st.caption(
    "Predictions are estimates based on historical data, "
    "not real-time traffic measurements."
)

