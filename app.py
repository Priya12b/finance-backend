from flask import Flask
from models import db
from flask_jwt_extended import JWTManager

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['JWT_SECRET_KEY'] = 'secretkey'

db.init_app(app)
jwt = JWTManager(app)

# Import routes
from routes.user_routes import user_bp
from routes.record_routes import record_bp
from routes.dashboard_routes import dashboard_bp
@app.route('/')
def home():
    return "Finance Backend API Running 🚀"

app.register_blueprint(user_bp)
app.register_blueprint(record_bp)
app.register_blueprint(dashboard_bp)


@app.errorhandler(404)
def not_found(e):
    return {"error": "Route not found"}, 404

@app.errorhandler(500)
def server_error(e):
    return {"error": "Internal server error"}, 500


# Create DB
with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)


    