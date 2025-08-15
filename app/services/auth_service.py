import datetime
import jwt
from flask import current_app
from app import db
from app.models.user import User
from app.schemas.auth import UserRegisterSchema

def register_user(data: UserRegisterSchema):
    """
    Registers a new user.
    """
    if User.query.filter_by(email=data.email).first():
        return None, "User with this email already exists."

    new_user = User(
        email=data.email,
        full_name=data.full_name,
        company_name=data.company_name
    )
    new_user.set_password(data.password)
    db.session.add(new_user)
    db.session.commit()

    return new_user, "User registered successfully."

def login_user(email, password):
    """
    Logs in a user and returns a JWT token.
    """
    user = User.query.filter_by(email=email).first()
    if user and user.check_password(password):
        return user
    return None

def generate_token(user_id):
    """
    Generates a JWT token.
    """
    try:
        payload = {
            'exp': datetime.datetime.utcnow() + datetime.timedelta(days=1, seconds=0),
            'iat': datetime.datetime.utcnow(),
            'sub': str(user_id)
        }
        return jwt.encode(
            payload,
            current_app.config.get('JWT_SECRET_KEY'),
            algorithm='HS256'
        )
    except Exception as e:
        return str(e)
