from flask import Blueprint, render_template
from flask_login import login_required
from app.models.health_record import HealthRecord
from app.models.alert import Alert
from app.models.risk_assessment import RiskAssessment
from app import db

analytics_bp = Blueprint("analytics", __name__, url_prefix="/analytics")


@analytics_bp.route("/")
@login_required
def index():
    health_trends = HealthRecord.query.order_by(HealthRecord.recorded_at.asc()).limit(100).all()
    alert_counts = db.session.query(Alert.alert_type, db.func.count(Alert.id)).group_by(Alert.alert_type).all()
    risk_distribution = db.session.query(RiskAssessment.category, db.func.count(RiskAssessment.id)).group_by(RiskAssessment.category).all()

    return render_template(
        "analytics.html",
        health_trends=health_trends,
        alert_counts=alert_counts,
        risk_distribution=risk_distribution,
    )
