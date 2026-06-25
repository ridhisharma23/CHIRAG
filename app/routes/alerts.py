from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from app.models.alert import Alert
from app.models.soldier import Soldier
from app import db

alerts_bp = Blueprint("alerts", __name__, url_prefix="/alerts")


@alerts_bp.route("/")
@login_required
def index():
    alerts = Alert.query.order_by(Alert.created_at.desc()).limit(40).all()
    return render_template("alerts.html", alerts=alerts)


@alerts_bp.route("/acknowledge/<int:alert_id>", methods=["POST"])
@login_required
def acknowledge(alert_id):
    alert = Alert.query.get_or_404(alert_id)
    alert.acknowledged = True
    db.session.commit()
    flash("Alert acknowledged.", "success")
    return redirect(url_for("alerts.index"))


@alerts_bp.route("/resolve/<int:alert_id>", methods=["POST"])
@login_required
def resolve(alert_id):
    alert = Alert.query.get_or_404(alert_id)
    alert.resolved = True
    db.session.commit()
    flash("Alert resolved.", "success")
    return redirect(url_for("alerts.index"))
