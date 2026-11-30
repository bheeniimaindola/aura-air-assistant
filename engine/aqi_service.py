import requests
import streamlit as st


class AQIService:
    PRESETS = {
        "Severe Smog Tier (Delhi/NCR)": {
            "aqi": 425,
            "pm25": 380.5,
            "pm10": 490.0,
            "humidity": 78,
            "wind_speed": 3.2,
            "status": "Hazardous"
        },
        "Moderate Urban Pollution": {
            "aqi": 135,
            "pm25": 49.2,
            "pm10": 85.0,
            "humidity": 60,
            "wind_speed": 8.5,
            "status": "Unhealthy for Sensitive Groups"
        },
        "Clear Coastal Day": {
            "aqi": 28,
            "pm25": 6.8,
            "pm10": 14.2,
            "humidity": 55,
            "wind_speed": 14.0,
            "status": "Good"
        }
    }

    @staticmethod
    def get_telemetry(preset_name="Severe Smog Tier (Delhi/NCR)", api_key=None, lat=None, lon=None) -> dict[str, int | float | str | bool]:
        """Fetches real-time AQI telemetry or falls back seamlessly to realistic mock presets."""
        if api_key and lat and lon:
            try:
                url = f"http://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid={api_key}"
                res = requests.get(url, timeout=5).json()
                components = res['list'][0]['components']
                pm25 = float(components.get('pm2_5', 50.0))
                pm10 = float(components.get('pm10', 80.0))

                aqi = int(pm25 * 2.1)
                status = "Hazardous" if aqi > 300 else ("Unhealthy" if aqi > 150 else "Moderate")

                return {
                    "aqi": aqi,
                    "pm25": pm25,
                    "pm10": pm10,
                    "humidity": 65,
                    "wind_speed": 6.0,
                    "status": status,
                    "is_live": True
                }
            except Exception:
                pass

        data = AQIService.PRESETS.get(preset_name, AQIService.PRESETS["Severe Smog Tier (Delhi/NCR)"]).copy()
        data["is_live"] = False
        return data


@st.cache_data(ttl=300)
def get_cached_telemetry(preset_name):
    return AQIService.get_telemetry(preset_name=preset_name)


