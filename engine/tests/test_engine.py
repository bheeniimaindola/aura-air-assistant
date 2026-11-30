# tests/test_engine.py
from engine.aqi_service import AQIService
from engine.impact_calculator import ImpactCalculator
from engine.prompt_builder import PromptBuilder

def test_aqi_service_preset():
    telemetry = AQIService.get_telemetry("Severe Smog Tier (Delhi/NCR)")
    assert telemetry["aqi"] == 425
    assert telemetry["status"] == "Hazardous"

def test_impact_calculator():
    metrics = ImpactCalculator.calculate_metrics(425, 380.5, "Metro / Train", "Asthmatic / Respiratory", True)
    assert "pm25_avoided_pct" in metrics
    assert metrics["co2_saved_kg"] == 2.4

def test_prompt_builder():
    telemetry = AQIService.get_telemetry("Severe Smog Tier (Delhi/NCR)")
    profile = {"vulnerability": "Asthmatic / Respiratory", "commute": "Metro / Train", "has_purifier": True, "has_plants": False, "leaks_sealed": True}
    prompt = PromptBuilder.build_structured_prompt(telemetry, profile)
    assert "ENVIRONMENTAL TELEMETRY" in prompt
    