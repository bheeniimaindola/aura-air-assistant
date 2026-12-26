# Aura Air Assistant — Solving "Actionable Latency" in Delhi-NCR

**Live App:** [https://aura-air-assistant.streamlit.app/](https://aura-air-assistant.streamlit.app/)  
**Challenge 01 Research Teardown:** [LinkedIn Post (`#ProveItWithIRYS`)](https://lnkd.in/p/gGPebZCK)

## The Problem: Actionable Latency
Every winter in Delhi-NCR, air-quality dashboards scream lagged city-wide numbers (e.g., AQI 337 — *"Very Poor"*), leaving commuters with vague advice and zero immediate feedback. This creates **Actionable Latency**—a point-of-decision intention–action gap that triggers **Alert Fatigue** and causes users to mute notifications.

## The Solution
**Aura Air Assistant** converts passive AQI severity reporting into **pre-departure, actionable micro-nudges**:
- **AQI Presets & Live Fallback (`engine/aqi_service.py`):** Reliable air-quality ingestion with instant fallback presets so commuters aren't blocked by API downtime.
- **Personal Impact & Risk Scoring (`engine/impact_calculator.py`):** Calculates estimated PM2.5 inhalation reduction, CO2e savings, and personal exposure risk scores.
- **Structured AI Coaching (`engine/prompt_builder.py`):** Generates grounded, context-aware Gemini prompts tailored to daily routines rather than generic "wear a mask" alerts.
- **Interactive UI (`UI/components.py` & `app.py`):** Clean Streamlit interface built for fast pre-departure decision-making.

## Quickstart (Run Locally)
```bash
git clone [https://github.com/bheeniimaindola/aura-air-assistant.git](https://github.com/bheeniimaindola/aura-air-assistant.git)
cd aura-air-assistant
pip install -r requirements.txt
streamlit run app.py
