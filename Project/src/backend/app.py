from dotenv import load_dotenv
load_dotenv()

from flask import Flask
from flask_cors import CORS
from config import Settings

# Initialize Flask app
app = Flask(__name__)

# Load settings
settings = Settings()

# Configure CORS
CORS(app, 
     supports_credentials=True, 
     origins=[settings.FRONTEND_URL],
     allow_headers=["Content-Type", "Authorization"],
     methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"])

# Secret key for sessions
app.config['SECRET_KEY'] = settings.SECRET_KEY

# Register blueprints
from routes.auth import auth_bp
from routes.tasks import tasks_bp
from routes.leaderboard import leaderboard_bp
app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(tasks_bp, url_prefix='/api/tasks')
app.register_blueprint(leaderboard_bp, url_prefix='/api/leaderboard')

# Health check endpoint
@app.route("/api/health", methods=["GET"])
def health():
    return {"status": "ok"}, 200

# Initialize database on startup (with error handling)
print("=" * 50)
print("Initializing database...")
print("=" * 50)

with app.app_context():
    try:
        from database import initialize_database
        initialize_database()
        print("✅ Database initialized successfully!")
    except Exception as e:
        print(f"⚠️  Database connection failed: {e}")
        print("⚠️  Server will run without database (auth disabled)")

if __name__ == "__main__":
    print(f"✅ Server running on http://localhost:5050")
    app.run(host="0.0.0.0", port=5050, debug=settings.DEBUG)
