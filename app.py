import streamlit as st
import os
from engine.aqi_service import AQIService
from engine.impact_calculator import ImpactCalculator
from engine.prompt_builder import PromptBuilder
from UI.components import render_aqi_gauge, render_impact_cards

st.set_page_config(page_title="Aura - Urban Air Quality Assistant", page_icon="🌬️", layout="wide")

st.title("🌬️ Aura — Urban Air Quality & Daily Routine Assistant")
st.caption("Context-Aware Personal Survival Routines & Carbon Impact Analytics")

# Sidebar Configuration
st.sidebar.header("🌍 Atmospheric Telemetry")
preset = st.sidebar.selectbox("Select Environmental Preset", list(AQIService.PRESETS.keys()))
telemetry = AQIService.get_telemetry(preset_name=preset)

st.sidebar.markdown("---")
st.sidebar.header("👤 Personal Context")
vulnerability = st.sidebar.selectbox("Health Profile", ["Asthmatic / Respiratory", "Children / Elderly", "Healthy Adult"])
commute = st.sidebar.selectbox("Primary Commute", ["Metro / Train", "Electric Vehicle (EV)", "Walking / Cycling", "Petrol / Diesel Vehicle"])
has_purifier = st.sidebar.checkbox("Air Purifier Available", value=True)
has_plants = st.sidebar.checkbox("Indoor Air Plants", value=False)
leaks_sealed = st.sidebar.checkbox("Windows & Doors Sealed", value=True)

profile = {
    "vulnerability": vulnerability,
    "commute": commute,
    "has_purifier": has_purifier,
    "has_plants": has_plants,
    "leaks_sealed": leaks_sealed
}

# Main Layout
col_left, col_right = st.columns([1, 2])

with col_left:
    render_aqi_gauge(telemetry['aqi'], telemetry['status'])
    st.write("")
    st.markdown("### 📊 Live Sensor Telemetry")
    st.json({
        "PM2.5 Concentration": f"{telemetry['pm25']} µg/m³",
        "PM10 Concentration": f"{telemetry['pm10']} µg/m³",
        "Relative Humidity": f"{telemetry['humidity']}%",
        "Wind Velocity": f"{telemetry['wind_speed']} km/h"
    })

with col_right:
    st.markdown("### 🎯 Quantified Health & Environmental Impact")
    metrics = ImpactCalculator.calculate_metrics(
        telemetry['aqi'], telemetry['pm25'], commute, vulnerability, has_purifier
    )
    render_impact_cards(metrics)
    
    st.markdown("---")
    st.markdown("### 🤖 Context-Aware AI Daily Routine")
    
    prompt = PromptBuilder.build_structured_prompt(telemetry, profile)
    
    with st.expander("🔍 Inspect System Prompt Payload"):
        st.code(prompt, language="markdown")
        
    if st.button("✨ Generate My Smog-Aware Routine", type="primary", use_container_width=True):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            st.warning("🔑 `GEMINI_API_KEY` not detected in environment variables. Showing fallback execution sample.")
            st.markdown("""
            ### 1. 🕒 Hourly Safe-Ventilation Schedule
            * **12:30 PM - 01:00 PM**: Flushed inversion window. Thermal updrafts temporarily lower surface PM2.5 levels. Open cross-ventilation windows for 15 minutes max.

            ### 2. 😷 Smog-Aware Commute Strategy
            * **Mask Rating Required**: FFP2 / N95 with active carbon filter.
            * **Metro Routing**: Walk inside underground corridors; avoid ground-level bus terminals between 7:00 AM - 9:30 AM during ground inversion.

            ### 3. 🏡 DIY Indoor Air Safety Hacks
            * **Micro-Mopping**: Perform wet-mopping with tea tree oil droplets at 8:00 AM to trap settled dust.
            * **Plant Placement**: Move Snake Plants (*Sansevieria*) near bed headboards for nocturnal O2 release.

            ### 4. 🌱 Sustainable Low-Emission Swaps
            * Swapping your personal vehicle for Metro today prevented **2.4 kg CO2e** from entering the immediate urban canopy.
            """)
        else:
            from google import genai
            client = genai.Client(api_key=api_key)
            with st.spinner("Analyzing atmospheric inversion and personal context..."):
                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=prompt
                )
                st.markdown(response.text)

