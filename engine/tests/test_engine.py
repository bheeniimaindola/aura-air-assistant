from engine.aqi_service import AQIService, get_cached_telemetry
from engine.impact_calculator import ImpactCalculator
from engine.prompt_builder import PromptBuilder

def test_aqi_service_presets():
    telemetry = AQIService.get_telemetry("Severe Smog Tier (Delhi/NCR)")
    assert telemetry["aqi"] == 425
    assert telemetry["status"] == "Hazardous"
    
    coastal = AQIService.get_telemetry("Clear Coastal Day")
    assert coastal["aqi"] == 28

def test_impact_calculator_variations():
    metrics = ImpactCalculator.calculate_metrics(425, 380.5, "Metro / Train", "Asthmatic / Respiratory", True)
    assert "pm25_avoided_pct" in metrics
    assert metrics["co2_saved_kg"] == 2.4
    
    ev_metrics = ImpactCalculator.calculate_metrics(100, 30.0, "Electric Vehicle (EV)", "Healthy Adult", False)
    assert ev_metrics["co2_saved_kg"] == 1.8

def test_prompt_builder_payload():
    telemetry = AQIService.get_telemetry("Severe Smog Tier (Delhi/NCR)")
    profile = {
        "vulnerability": "Asthmatic / Respiratory",
        "commute": "Metro / Train",
        "has_purifier": True,
        "has_plants": False,
        "leaks_sealed": True
    }
    prompt = PromptBuilder.build_structured_prompt(telemetry, profile)
    assert "ENVIRONMENTAL TELEMETRY" in prompt
    assert "USER PROFILE & CONTEXT" in prompt

def test_cached_telemetry():
    res = get_cached_telemetry("Severe Smog Tier (Delhi/NCR)")
    assert res["aqi"] == 425