from flask import Blueprint, render_template
from flask_login import login_required
from app.models.mission import Mission
from app.models.soldier import Soldier

missions_bp = Blueprint("missions", __name__, url_prefix="/missions")


@missions_bp.route("/")
@login_required
def index():
    missions = Mission.query.order_by(Mission.updated_at.desc()).all()
    return render_template("missions.html", missions=missions)
