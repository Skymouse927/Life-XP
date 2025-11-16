from dotenv import load_dotenv
load_dotenv()

from flask import Flask
from flask_cors import CORS
from config import Settings
from database import initialize_database
from routes.auth import auth_bp

# Initialize Flask app
app = Flask(__name__)

# Load settings
settings = Settings()

# Configure CORS
CORS(app, supports_credentials=True, origins=[settings.FRONTEND_URL])

# Secret key for sessions
app.config['SECRET_KEY'] = settings.SECRET_KEY

# Register blueprints

app.register_blueprint(auth_bp, url_prefix='/api/auth')

# Health check endpoint
@app.route("/api/health", methods=["GET"])
def health():
    return {"status": "ok"}, 200

# Initialize database on startup
print("=" * 50)
print("Initializing database...")
print("=" * 50)

with app.app_context():
    initialize_database()

if __name__ == "__main__":
    print(f"✅ Server running on http://localhost:5050")
    app.run(host="0.0.0.0", port=5050, debug=settings.DEBUG)
