from app import db
from app.models.base import BaseModel


class RiskAssessment(BaseModel):
    __tablename__ = "risk_assessments"

    id = db.Column(db.Integer, primary_key=True)
    soldier_id = db.Column(db.Integer, db.ForeignKey("soldiers.id"), nullable=False)
    category = db.Column(db.String(32), nullable=False)
    risk_score = db.Column(db.Float, nullable=False)
    recommendation = db.Column(db.String(512), nullable=True)
    assessed_at = db.Column(db.DateTime, nullable=False)

    soldier = db.relationship("Soldier", back_populates="risk_assessments")
