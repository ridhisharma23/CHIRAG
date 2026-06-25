from app import db
from app.models.base import BaseModel


class Mission(BaseModel):
    __tablename__ = "missions"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), nullable=False)
    status = db.Column(db.String(64), nullable=False, default="Planning")
    health_readiness = db.Column(db.Float, nullable=False, default=0.0)
    mission_risk_score = db.Column(db.Float, nullable=False, default=0.0)
    progress = db.Column(db.Integer, nullable=False, default=0)
    leader_id = db.Column(db.Integer, db.ForeignKey("soldiers.id"), nullable=True)
    assigned_soldiers = db.relationship(
        "Soldier",
        secondary="mission_assignments",
        backref=db.backref("missions", lazy="dynamic"),
    )
    leader = db.relationship("Soldier", back_populates="active_mission", foreign_keys=[leader_id])


class MissionAssignment(db.Model):
    __tablename__ = "mission_assignments"
    mission_id = db.Column(db.Integer, db.ForeignKey("missions.id"), primary_key=True)
    soldier_id = db.Column(db.Integer, db.ForeignKey("soldiers.id"), primary_key=True)
