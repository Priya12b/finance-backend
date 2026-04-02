from flask import Blueprint, request, jsonify
from models import db, User
from utils.auth import generate_token

user_bp = Blueprint('user', __name__)

@user_bp.route('/register', methods=['POST'])
def register():
    data = request.json

    user = User(
        name=data['name'],
        email=data['email'],
        password=data['password'],
        role=data['role']
    )
    db.session.add(user)
    db.session.commit()

    return jsonify({"msg": "User created"})


@user_bp.route('/login', methods=['POST'])
def login():
    data = request.json

    user = User.query.filter_by(email=data['email'], password=data['password']).first()

    if not user:
        return jsonify({"msg": "Invalid credentials"}), 401
    
    if not user or not user.is_active:
        return jsonify({"msg": "User inactive or invalid"}), 403

    token = generate_token(user)
    return jsonify({"token": token})