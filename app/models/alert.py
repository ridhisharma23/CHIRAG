from app import db
from app.models.base import BaseModel


class Alert(BaseModel):
    __tablename__ = "alerts"

    id = db.Column(db.Integer, primary_key=True)
    soldier_id = db.Column(db.Integer, db.ForeignKey("soldiers.id"), nullable=False)
    alert_type = db.Column(db.String(64), nullable=False)
    severity = db.Column(db.String(32), nullable=False)
    message = db.Column(db.String(512), nullable=False)
    acknowledged = db.Column(db.Boolean, default=False, nullable=False)
    resolved = db.Column(db.Boolean, default=False, nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.now(), nullable=False)

    soldier = db.relationship("Soldier", back_populates="alerts")
