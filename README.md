# Aura — Urban Air Quality & Daily Routine Assistant

## Chosen Vertical
PromptWars Challenge 06 — Urban Air Quality Assistant. Designed for urban residents (including people who want quick, direct guidance without navigating complex menus) to check air quality telemetry and get daily routines.

## Approach and Logic
- Combines atmospheric telemetry presets/data with personal context inputs (health profile, commute mode, air purifier availability, indoor plants, and sealed windows/doors) in `app.py`.
- Computes quantified health and environmental impact metrics (`ImpactCalculator`) and builds a structured context prompt (`PromptBuilder`) sent to Google GenAI (`gemini-2.5-flash`) when an API key is available, with a fallback routine when `GEMINI_API_KEY` is unset.

## How the Solution Works
1. User selects an atmospheric preset and personal context options in the Streamlit sidebar.
2. The dashboard renders AQI gauge and sensor metrics alongside impact cards.
3. Clicking **Generate My Smog-Aware Routine** sends the structured prompt to `gemini-2.5-flash` (or displays the fallback routine if no API key is configured) covering safe ventilation windows, commute strategy, indoor safety hacks, and low-emission swaps.

## Assumptions Made
- `GEMINI_API_KEY` is supplied via environment variables rather than hardcoded in source files.
- Preset/mock telemetry and fallback routines allow the UI and workflow to be inspected even when live external APIs or keys are unavailable.