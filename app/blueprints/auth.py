import datetime
from flask import Blueprint, request, jsonify
from pydantic import ValidationError
from app.schemas.auth import UserRegisterSchema, UserLoginSchema
from app.services import auth_service

auth = Blueprint('auth', __name__)

@auth.route('/register', methods=['POST'])
def register():
    """
    User registration endpoint.
    """
    try:
        data = UserRegisterSchema(**request.json)
    except ValidationError as e:
        return jsonify({"error": "Invalid input", "details": e.errors()}), 400

    user, message = auth_service.register_user(data)
    if not user:
        return jsonify({"error": message}), 409

    token = auth_service.generate_token(user.id)
    return jsonify({
        "message": message,
        "user_id": user.id,
        "token": token
    }), 201

@auth.route('/login', methods=['POST'])
def login():
    """
    User login endpoint.
    """
    try:
        data = UserLoginSchema(**request.json)
    except ValidationError as e:
        return jsonify({"error": "Invalid input", "details": e.errors()}), 400

    user = auth_service.login_user(data.email, data.password)
    if not user:
        return jsonify({"error": "Invalid email or password"}), 401

    token = auth_service.generate_token(user.id)
    expires_at = datetime.datetime.utcnow() + datetime.timedelta(days=1)

    return jsonify({
        "user_id": user.id,
        "token": token,
        "expires_at": expires_at.isoformat() + "Z"
    }), 200
