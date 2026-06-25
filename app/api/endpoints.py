from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, create_access_token
from app.models.soldier import Soldier
from app.models.health_record import HealthRecord
from app.models.alert import Alert
from app.models.risk_assessment import RiskAssessment
from app.models.notification import Notification
from app.services.ai_service import generate_risk_score, classify_risk, generate_recommendations
from app import db

api_bp = Blueprint("api", __name__)


@api_bp.route("/login", methods=["POST"])
def api_login():
    payload = request.json or {}
    username = payload.get("username")
    password = payload.get("password")
    from app.services.auth_service import authenticate_user
    user = authenticate_user(username, password)
    if not user:
        return jsonify({"message": "Invalid credentials"}), 401

    access_token = create_access_token(identity={"id": user.id, "role": user.role})
    return jsonify({"access_token": access_token, "user": {"username": user.username, "role": user.role}})


@api_bp.route("/soldiers", methods=["GET"])
@jwt_required()
def get_soldiers():
    soldiers = Soldier.query.all()
    results = []
    for soldier in soldiers:
        last_record = soldier.health_records.order_by(HealthRecord.recorded_at.desc()).first()
        results.append({
            "id": soldier.id,
            "soldier_id": soldier.soldier_id,
            "name": soldier.name,
            "rank": soldier.rank,
            "battalion": soldier.battalion,
            "status": soldier.status,
            "last_update": soldier.last_update,
            "heart_rate": last_record.heart_rate if last_record else None,
            "temperature": last_record.temperature if last_record else None,
            "stress_level": last_record.stress_level if last_record else None,
            "fatigue_level": last_record.fatigue_level if last_record else None,
            "risk_score": last_record.risk_score if last_record else None,
        })
    return jsonify(results)


@api_bp.route("/soldier/<int:soldier_id>", methods=["GET"])
@jwt_required()
def get_soldier(soldier_id):
    soldier = Soldier.query.get_or_404(soldier_id)
    last_records = soldier.health_records.order_by(HealthRecord.recorded_at.desc()).limit(12).all()
    return jsonify({
        "id": soldier.id,
        "soldier_id": soldier.soldier_id,
        "name": soldier.name,
        "rank": soldier.rank,
        "battalion": soldier.battalion,
        "status": soldier.status,
        "last_update": soldier.last_update,
        "health_records": [
            {
                "heart_rate": record.heart_rate,
                "temperature": record.temperature,
                "stress_level": record.stress_level,
                "fatigue_level": record.fatigue_level,
                "risk_score": record.risk_score,
                "recorded_at": record.recorded_at,
            }
            for record in last_records
        ],
    })


@api_bp.route("/health", methods=["POST"])
@jwt_required()
def post_health():
    payload = request.json or {}
    soldier_id = payload.get("soldier_id")
    heart_rate = payload.get("heart_rate")
    temperature = payload.get("temperature")
    stress_level = payload.get("stress_level")
    fatigue_level = payload.get("fatigue_level")
    soldier = Soldier.query.filter_by(id=soldier_id).first()
    if not soldier:
        return jsonify({"message": "Soldier not found"}), 404

    risk_score = generate_risk_score(payload)
    health_record = HealthRecord(
        soldier_id=soldier.id,
        heart_rate=heart_rate,
        temperature=temperature,
        stress_level=stress_level,
        fatigue_level=fatigue_level,
        risk_score=risk_score,
        recorded_at=payload.get("recorded_at"),
    )
    db.session.add(health_record)
    db.session.commit()

    category = classify_risk(risk_score)
    recommendation = generate_recommendations(risk_score, category)
    risk = RiskAssessment(
        soldier_id=soldier.id,
        category=category,
        risk_score=risk_score,
        recommendation=recommendation,
        assessed_at=payload.get("recorded_at"),
    )
    db.session.add(risk)
    db.session.commit()
    return jsonify({"message": "Health data recorded", "risk_score": risk_score}), 201


@api_bp.route("/alerts", methods=["POST"])
@jwt_required()
def post_alert():
    payload = request.json or {}
    soldier_id = payload.get("soldier_id")
    alert_type = payload.get("alert_type")
    severity = payload.get("severity")
    message = payload.get("message")

    soldier = Soldier.query.filter_by(id=soldier_id).first()
    if not soldier:
        return jsonify({"message": "Soldier not found"}), 404

    alert = Alert(
        soldier_id=soldier.id,
        alert_type=alert_type,
        severity=severity,
        message=message,
    )
    db.session.add(alert)
    db.session.commit()
    return jsonify({"message": "Alert created", "alert_id": alert.id}), 201


@api_bp.route("/dashboard", methods=["GET"])
@jwt_required()
def get_dashboard():
    total_soldiers = Soldier.query.count()
    active_soldiers = Soldier.query.filter(Soldier.status == "Active").count()
    critical_alerts = Alert.query.filter(Alert.severity == "Critical", Alert.resolved == False).count()
    health_samples = HealthRecord.query.order_by(HealthRecord.recorded_at.desc()).limit(50).all()
    return jsonify({
        "total_soldiers": total_soldiers,
        "active_soldiers": active_soldiers,
        "critical_alerts": critical_alerts,
        "average_heart_rate": sum(r.heart_rate for r in health_samples) / len(health_samples) if health_samples else 0,
        "average_temperature": sum(r.temperature for r in health_samples) / len(health_samples) if health_samples else 0,
    })


@api_bp.route("/analytics", methods=["GET"])
@jwt_required()
def get_analytics():
    trend_records = HealthRecord.query.order_by(HealthRecord.recorded_at.asc()).limit(100).all()
    risk_distribution = db.session.query(RiskAssessment.category, db.func.count(RiskAssessment.id)).group_by(RiskAssessment.category).all()
    alert_history = db.session.query(Alert.alert_type, db.func.count(Alert.id)).group_by(Alert.alert_type).all()
    return jsonify({
        "health_trends": [
            {
                "recorded_at": record.recorded_at,
                "heart_rate": record.heart_rate,
                "temperature": record.temperature,
                "stress_level": record.stress_level,
                "fatigue_level": record.fatigue_level,
            }
            for record in trend_records
        ],
        "risk_distribution": [{"category": row[0], "count": row[1]} for row in risk_distribution],
        "alert_frequency": [{"alert_type": row[0], "count": row[1]} for row in alert_history],
    })
