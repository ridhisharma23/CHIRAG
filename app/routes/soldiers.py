from flask import Blueprint, render_template, request
from flask_login import login_required
from app.models.soldier import Soldier
from app.models.health_record import HealthRecord
from app.models.risk_assessment import RiskAssessment
from app.models.alert import Alert

soldiers_bp = Blueprint("soldiers", __name__, url_prefix="/soldiers")


@soldiers_bp.route("/")
@login_required
def index():
    page = request.args.get("page", 1, type=int)
    search = request.args.get("search", "")
    sort = request.args.get("sort", "last_update")
    status_filter = request.args.get("status", "")

    query = Soldier.query
    if search:
        query = query.filter(
            Soldier.name.ilike(f"%{search}%") |
            Soldier.soldier_id.ilike(f"%{search}%") |
            Soldier.rank.ilike(f"%{search}%") |
            Soldier.battalion.ilike(f"%{search}%")
        )
    if status_filter:
        query = query.filter(Soldier.status == status_filter)
    if sort == "risk_score":
        query = query.join(HealthRecord).order_by(HealthRecord.risk_score.desc())
    else:
        query = query.order_by(Soldier.last_update.desc())

    soldiers_page = query.paginate(page=page, per_page=12)
    for soldier in soldiers_page.items:
        soldier.last_record = soldier.health_records.order_by(HealthRecord.recorded_at.desc()).first()
    return render_template("soldiers.html", soldiers=soldiers_page, search=search, status_filter=status_filter, sort=sort)


@soldiers_bp.route("/<int:soldier_id>")
@login_required
def profile(soldier_id):
    soldier = Soldier.query.get_or_404(soldier_id)
    recent_records = HealthRecord.query.filter_by(soldier_id=soldier.id).order_by(HealthRecord.recorded_at.desc()).limit(12).all()
    risk_history = RiskAssessment.query.filter_by(soldier_id=soldier.id).order_by(RiskAssessment.assessed_at.desc()).limit(8).all()
    recent_alerts = Alert.query.filter_by(soldier_id=soldier.id).order_by(Alert.created_at.desc()).limit(4).all()
    return render_template(
        "soldier_profile.html",
        soldier=soldier,
        recent_records=recent_records,
        risk_history=risk_history,
        recent_alerts=recent_alerts,
    )
