from app import db
from app.models.base import BaseModel


class Notification(BaseModel):
    __tablename__ = "notifications"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(128), nullable=False)
    body = db.Column(db.String(512), nullable=False)
    category = db.Column(db.String(64), nullable=False)
    read = db.Column(db.Boolean, default=False, nullable=False)
    shipped_at = db.Column(db.DateTime, nullable=True)
