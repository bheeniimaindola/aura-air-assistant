import html

class PromptBuilder:
    @staticmethod
    def sanitize_input(text: str) -> str:
        """Sanitizes context inputs to prevent prompt injection or broken formatting."""
        if not isinstance(text, str):
            return str(text)
        cleaned = html.escape(text.strip())
        return cleaned[:300]  # Cap length for safety

    @staticmethod
    def build_structured_prompt(telemetry, profile):
        """Generates a deterministic context-aware prompt payload for GenAI execution."""
        vulnerability = PromptBuilder.sanitize_input(profile.get('vulnerability', 'Healthy Adult'))
        commute = PromptBuilder.sanitize_input(profile.get('commute', 'Metro / Train'))
        
        return f"""
System Role: You are Aura, an elite AI Urban Air Quality & Human Health Assistant.
Analyze the following environmental telemetry and user lifestyle profile to construct a hyper-personalized daily routine.

ENVIRONMENTAL TELEMETRY:
- AQI: {telemetry['aqi']} ({telemetry['status']})
- PM2.5: {telemetry['pm25']} µg/m³
- PM10: {telemetry['pm10']} µg/m³
- Humidity: {telemetry['humidity']}%
- Wind Speed: {telemetry['wind_speed']} km/h

USER PROFILE & CONTEXT:
- Vulnerability Level: {vulnerability}
- Primary Commute: {commute}
- Indoor Setup: Air Purifier: {profile['has_purifier']}, Plants: {profile['has_plants']}, Air Leaks Sealed: {profile['leaks_sealed']}

REQUIRED OUTPUT FORMAT (Return clean Markdown):

### 1.  Hourly Safe-Ventilation Schedule
Specify exact 15-to-30 minute time windows when thermal inversion lifts to open windows safely today, or explicitly advise keeping windows sealed.

### 2.  Smog-Aware Commute Strategy
Detail transit recommendations, specific mask grade required (e.g., N95 vs FFP2), and exposure minimization tactics for their commute ({commute}).

### 3.  DIY Indoor Air Safety Hacks
Provide 3 immediate, low-cost actionable indoor hacks (humidity balancing, wet-mopping protocols, plant placement) tailored to their profile.

### 4.  Sustainable Low-Emission Swaps
Suggest 2 immediate eco-friendly actions that cut personal exposure while lowering urban emissions.
"""