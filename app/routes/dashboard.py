from flask import Blueprint, render_template
from flask_login import login_required
from app.models.soldier import Soldier
from app.models.alert import Alert
from app.models.mission import Mission
from app.models.health_record import HealthRecord
from app import db


dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/")
@login_required
def index():
    total_soldiers = Soldier.query.count()
    active_soldiers = Soldier.query.filter(Soldier.status == "Active").count()
    critical_alerts = Alert.query.filter(Alert.severity == "Critical", Alert.resolved == False).count()
    average_hr = db.session.query(db.func.avg(HealthRecord.heart_rate)).scalar() or 0
    average_temp = db.session.query(db.func.avg(HealthRecord.temperature)).scalar() or 0
    active_missions = Mission.query.filter(Mission.status != "Completed").count()
    soldiers = Soldier.query.order_by(Soldier.last_update.desc()).limit(5).all()

    return render_template(
        "dashboard.html",
        total_soldiers=total_soldiers,
        active_soldiers=active_soldiers,
        critical_alerts=critical_alerts,
        average_hr=round(average_hr, 1),
        average_temp=round(average_temp, 1),
        active_missions=active_missions,
        soldiers=soldiers,
    )
