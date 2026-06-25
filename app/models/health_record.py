from app import db
from app.models.base import BaseModel


class HealthRecord(BaseModel):
    __tablename__ = "health_records"

    id = db.Column(db.Integer, primary_key=True)
    soldier_id = db.Column(db.Integer, db.ForeignKey("soldiers.id"), nullable=False)
    heart_rate = db.Column(db.Integer, nullable=False)
    temperature = db.Column(db.Float, nullable=False)
    stress_level = db.Column(db.Integer, nullable=False)
    fatigue_level = db.Column(db.Integer, nullable=False)
    risk_score = db.Column(db.Float, nullable=False)
    recorded_at = db.Column(db.DateTime, nullable=False)

    soldier = db.relationship("Soldier", back_populates="health_records")
