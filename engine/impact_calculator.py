class ImpactCalculator:
    @staticmethod
    def calculate_metrics(aqi, pm25, commute_type, vulnerability, has_purifier):
        """Calculates concrete PM2.5 inhalation reduction, carbon savings, and risk index."""
        base_pm25_exposure = (pm25 * 12.0) / 1000.0  # mg per day
        
        mask_reduction = 0.85 if aqi > 200 else 0.50
        purifier_reduction = 0.60 if has_purifier else 0.15
        total_reduction_factor = min(0.92, mask_reduction * 0.5 + purifier_reduction * 0.5)
        
        pm25_avoided_pct = round(total_reduction_factor * 100, 1)
        
        commute_co2_map = {
            "Metro / Train": 2.4,
            "Electric Vehicle (EV)": 1.8,
            "Walking / Cycling": 3.1,
            "Petrol / Diesel Vehicle": 0.0
        }
        co2_saved = commute_co2_map.get(commute_type, 0.0)
        
        vulnerability_weight = {"Asthmatic / Respiratory": 1.5, "Children / Elderly": 1.3, "Healthy Adult": 1.0}
        v_mult = vulnerability_weight.get(vulnerability, 1.0)
        
        raw_risk = (aqi / 500.0) * 100 * v_mult
        mitigated_risk = raw_risk * (1 - (total_reduction_factor * 0.7))
        risk_avoidance_score = round(max(5.0, min(98.0, 100.0 - mitigated_risk)), 1)
        
        return {
            "pm25_avoided_pct": pm25_avoided_pct,
            "co2_saved_kg": co2_saved,
            "risk_avoidance_score": risk_avoidance_score
        }