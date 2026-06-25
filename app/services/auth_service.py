from typing import Optional
from app.models.user import User
from app import db


def get_user_by_username(username: str) -> Optional[User]:
    return User.query.filter_by(username=username).first()


def authenticate_user(username: str, password: str) -> Optional[User]:
    user = get_user_by_username(username)
    if user and user.check_password(password):
        return user
    return None


def create_user(username: str, email: str, password: str, role: str = "Operator") -> User:
    user = User(username=username, email=email, role=role)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    return user
