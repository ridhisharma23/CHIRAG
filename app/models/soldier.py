from app import db
from app.models.base import BaseModel


class Soldier(BaseModel):
    __tablename__ = "soldiers"

    id = db.Column(db.Integer, primary_key=True)
    soldier_id = db.Column(db.String(32), unique=True, nullable=False)
    name = db.Column(db.String(128), nullable=False)
    rank = db.Column(db.String(64), nullable=False)
    battalion = db.Column(db.String(128), nullable=False)
    status = db.Column(db.String(64), nullable=False, default="Active")
    last_update = db.Column(db.DateTime, nullable=True)
    active_mission = db.relationship("Mission", back_populates="leader", uselist=False)
    health_records = db.relationship("HealthRecord", back_populates="soldier", lazy="dynamic")
    risk_assessments = db.relationship("RiskAssessment", back_populates="soldier", lazy="dynamic")
    alerts = db.relationship("Alert", back_populates="soldier", lazy="dynamic")
