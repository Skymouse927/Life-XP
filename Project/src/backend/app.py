# src/backend/app.py
from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from config import Config

# Initialize extensions
db = SQLAlchemy()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Initialize extensions
    db.init_app(app)
    CORS(app, supports_credentials=True, origins=[app.config['FRONTEND_URL']])
    
    # Register blueprints
    from routes.auth import auth_bp
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    
    @app.get("/api/health")
    def health():
        return {"status": "ok"}
    
    # Create tables
    with app.app_context():
        from models import Base, User
        db.create_all()
    
    return app

app = create_app()

if __name__ == "__main__":
    print("Booting Flask on http://localhost:5050 ...")
    app.run(host="0.0.0.0", port=5050, debug=True)