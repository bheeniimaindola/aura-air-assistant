import streamlit as st


def render_aqi_gauge(aqi, status):
    """Renders a color-coded visual AQI gauge card."""
    color = "#10B981" if aqi <= 50 else ("#F59E0B" if aqi <= 150 else ("#EF4444" if aqi <= 300 else "#8B5CF6"))
    st.markdown(
        f"""
        <div role="region" aria-label="Air Quality Index Gauge" style="background-color: #1F2937; border-left: 8px solid {color}; padding: 20px; border-radius: 10px; text-align: center;">
            <p style="color: #D1D5DB; margin: 0; font-size: 14px; text-transform: uppercase;">Current Air Quality Index</p>
            <h1 aria-live="polite" style="color: #FFFFFF; font-size: 56px; margin: 5px 0;">{aqi}</h1>
            <span role="status" style="background-color: {color}; color: #FFFFFF; padding: 4px 12px; border-radius: 20px; font-weight: bold; font-size: 14px;">
                {status}
            </span>
        </div>
        """,
        unsafe_allow_html=True
    )


def render_impact_cards(metrics):
    """Renders 3 key quantified impact metric cards side-by-side."""
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(
            label="🛡️ PM2.5 Inhalation Avoided",
            value=f"{metrics['pm25_avoided_pct']}%",
            help="Estimated percentage of fine particulate matter filtered out of your lungs today."
        )
    with col2:
        st.metric(
            label="🌱 CO2e Savings",
            value=f"{metrics['co2_saved_kg']} kg",
            help="Daily greenhouse gas emissions saved compared to driving a fossil fuel vehicle."
        )
    with col3:
        st.metric(
            label="📈 Risk Avoidance Score",
            value=f"{metrics['risk_avoidance_score']}/100",
            help="Comprehensive safety score derived from your profile protections and AQI level."
        )