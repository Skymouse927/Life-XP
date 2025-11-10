# src/backend/app.py
from flask import Flask
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.get("/api/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    print("Booting Flask on http://localhost:5000 ...")
    app.run(host="0.0.0.0", port=5050)