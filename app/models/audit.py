from app import db
from app.models.base import BaseModel


class AuditLog(BaseModel):
    __tablename__ = "audit_logs"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, nullable=True)
    action = db.Column(db.String(128), nullable=False)
    resource = db.Column(db.String(128), nullable=True)
    details = db.Column(db.String(512), nullable=True)
