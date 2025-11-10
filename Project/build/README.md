## Project Setup Guide

This document explains how to install dependencies, configure environment variables, and verify that both servers are running correctly.

---

### Repository Layout
This is useful if you want to tell chat how your Project directory looks like to avoid code issues.
```
Project/
├─ build/
├─ docs/
├─ src/
│ ├─ backend/
│ │ ├─ app.py
│ │ ├─ config.py
│ │ ├─ requirements.txt
│ │ ├─ routes/
│ │ ├─ tests/
│ │ └─ .venv/
│ └─ frontend/
│   ├─ index.html
│   ├─ package.json
│   ├─ package-lock.json
│   ├─ vite.config.js
│   └─ src/
│     ├─ App.jsx
│     ├─ main.jsx
│     └─ styles.css
└─ .env # Create your .env here
```

### Environment Variables (.env)

Create a file named **`.env`** in the project root (same level as `Project/`) and copy the following structure. Password and secret key are on gc. I have added my username as that isn't sensitive info.

This should be your `.env` file
```dotenv
# ===== Flask =====
FLASK_ENV=development
FLASK_DEBUG=1
SECRET_KEY=<something>
FLASK_APP=src/backend/app.py

# Dev CORS (point at Vite dev server)
VITE_API_URL=http://localhost:5050
FRONTEND_URL=http://localhost:5173

# ===== MySQL (shared university DB) =====
DB_HOST=riku.shoshin.uwaterloo.ca
DB_USER=a24rajpu
DB_PASSWORD=<password>
DB_NAME=<database_name>
```

### Backend Setup (Flask)
Create & activate the virtual environment. From the project root `Project/`, run:
```
cd src/backend
python3 -m venv .venv
source .venv/bin/activate # macOS / Linux
# Windows PowerShell:
# .venv\Scripts\Activate.ps1
```

Install backend requirements
```
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Run flask server
Run from the project root, `Project/` so Python recognizes the package:

```
python -m src.backend.app
```
Can also use `flask run`. `FLASK_APP=src/backend/app.py` ensures that.

You should see:

```
Booting Flask on http://localhost:5050 ...
* Running on http://127.0.0.1:5050
```
`5050` is the port I set at the time because 5000 was being used by some other project.

The `health.py` file is there to check if the backend works. Can be done by running `curl http://localhost:5050/api/health`.

#### Frontend Setup (React + Vite)
While flask is running, open a new terminal and from `Project/src/frontend`, run:

```
npm install
npm run dev
```

If you don't have npm, install it follow this link: https://nodejs.org/en/download

To check if both the frontend and backend are connected, while both servers are running, go to `http://localhost:5050/api/health`, and you should see `{ status: "ok" }`, meaning Frontend is connected with Flask API.