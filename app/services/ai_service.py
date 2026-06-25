from datetime import datetime
from typing import Dict, Any


def predict_fatigue(health_record: Dict[str, Any]) -> int:
    base = health_record.get("fatigue_level", 0)
    trend = int(base + (health_record.get("stress_level", 0) * 0.05))
    return min(max(trend, 0), 100)


def detect_health_anomaly(health_record: Dict[str, Any]) -> bool:
    if health_record.get("heart_rate", 0) > 140:
        return True
    if health_record.get("temperature", 0) > 39.0:
        return True
    if health_record.get("stress_level", 0) >= 85:
        return True
    return False


def estimate_stress(health_record: Dict[str, Any]) -> int:
    stress = health_record.get("stress_level", 0)
    fatigue = health_record.get("fatigue_level", 0)
    return min(max(int(stress + (fatigue * 0.25)), 0), 100)


def generate_risk_score(health_record: Dict[str, Any]) -> float:
    fatigue = health_record.get("fatigue_level", 0)
    stress = health_record.get("stress_level", 0)
    temperature = health_record.get("temperature", 0)
    heart_rate = health_record.get("heart_rate", 0)

    score = (
        fatigue * 0.4 +
        stress * 0.3 +
        (temperature - 36.5) * 10 * 0.2 +
        max(0, heart_rate - 60) * 0.1
    )
    return round(min(max(score, 0.0), 100.0), 2)


def generate_recommendations(risk_score: float, category: str) -> str:
    recommendations = {
        "SAFE": "Maintain operational readiness. Continue monitoring and hydrate the soldier.",
        "WARNING": "Review fatigue and stress protocols. Apply targeted rest and medical follow-up.",
        "HIGH RISK": "Escalate to medical team and reduce immediate mission exposure.",
        "CRITICAL": "Initiate emergency extraction protocol and full medical intervention.",
    }
    return recommendations.get(category, "Monitor sensor data and adjust command directives.")


def classify_risk(score: float) -> str:
    if score < 35:
        return "SAFE"
    if score < 60:
        return "WARNING"
    if score < 80:
        return "HIGH RISK"
    return "CRITICAL"
