# 🎮 LifeXP - Gamify Your Daily Life

**LifeXP** is a gamification platform that transforms your daily tasks into an RPG-style experience. Complete tasks, earn XP, build streaks, level up, and compete on the leaderboard!

## ✨ Features

- 🎯 **Task System**: 31 different tasks across 6 categories (Mental Health, Physical Health, Nutrition, Productivity, Hygiene, Bonus)
- 🔥 **Streak Tracking**: Build daily streaks for bonus XP rewards
- ⏱️ **Cooldown System**: Tasks have cooldowns to prevent spam (ranging from 1 hour to 24 hours)
- 📊 **XP & Leveling**: Earn XP to level up through 30 ranks
- 🏆 **Leaderboard**: Compete with other users globally
- 📈 **Profile Stats**: Track your progress across all categories

---

## 📁 Repository Layout

```
Project/
├─ build/
│  └─ README.md          # This file
├─ docs/                 # Test reports and coverage
├─ src/
│  ├─ backend/
│  │  ├─ app.py          # Flask application entry point
│  │  ├─ config.py       # Configuration management
│  │  ├─ requirements.txt
│  │  ├─ pytest.ini      # Test configuration
│  │  ├─ routes/         # API endpoints
│  │  │  ├─ auth.py      # Authentication routes
│  │  │  ├─ tasks.py     # Task completion routes
│  │  │  ├─ leaderboard.py
│  │  │  └─ health.py    # Health check endpoint
│  │  ├─ models/         # Database models
│  │  │  └─ user.py      # User model with XP/streak logic
│  │  ├─ tests/          # Test suite (16 test files)
│  │  └─ .venv/          # Python virtual environment
│  └─ frontend/
│     ├─ index.html
│     ├─ package.json
│     ├─ vite.config.js
│     └─ src/
│        ├─ App.jsx
│        ├─ main.jsx
│        ├─ components/  # React components
│        └─ styles.css
└─ .env                  # Environment variables (create this)
```

---

## 🔧 Environment Variables (.env)

Create a file named **`.env`** in the **Project root directory** (same level as `src/` and `build/`) with the following configuration:

```dotenv
# ===== Flask Configuration =====
# Sets Flask to development mode with debug logging
FLASK_ENV=development
FLASK_DEBUG=1

# Secret key for session management and security
# IMPORTANT: Use a strong, random string in production
# You can generate one with: python -c "import secrets; print(secrets.token_hex(32))"
SECRET_KEY=<your-secret-key-here>

# Tells Flask where to find the application entry point
FLASK_APP=src/backend/app.py

# ===== CORS Configuration =====
# Backend API URL (used by frontend to make requests)
VITE_API_URL=http://localhost:5050

# Frontend URL (used by backend for CORS)
FRONTEND_URL=http://localhost:5173

# ===== MySQL Database Configuration =====
# University shared database connection
DB_HOST=riku.shoshin.uwaterloo.ca
DB_USER=a24rajpu                    # Your university username
DB_PASSWORD=<your-db-password>      # Get from Google Classroom
DB_NAME=<your-database-name>        # Your assigned database name
```

### 📝 Notes on Environment Variables:

- **SECRET_KEY**: Required for Flask session security. Never commit this to Git!
- **Database Credentials**: Available on Google Classroom. Contact your team if you need access.
- **Port 5050**: The backend runs on port 5050 (not 5000) to avoid conflicts with other services.
- **CORS URLs**: These allow the frontend and backend to communicate during development.

---

## 🚀 Setup Instructions

### 1️⃣ Backend Setup (Flask)

Navigate to the backend directory and create a virtual environment:

```bash
cd src/backend
python3 -m venv .venv
```

Activate the virtual environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1

# Windows Command Prompt
.venv\Scripts\activate.bat
```

Install dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 2️⃣ Run the Flask Server

**Important**: Run from the **Project root directory** (not from `src/backend`) so Python can recognize the package structure:

```bash
# Make sure you're in Project/ directory
cd ../..  # if you're still in src/backend

# Run the Flask app
python -m src.backend.app
```

Alternatively, you can use:

```bash
flask run
```

The `FLASK_APP=src/backend/app.py` environment variable ensures Flask knows where to find the app.

You should see:

```
Booting Flask on http://localhost:5050 ...
 * Running on http://127.0.0.1:5050
```

**Health Check**: Verify the backend is running:

```bash
curl http://localhost:5050/api/health
```

Expected response: `{"status": "ok"}`

### 3️⃣ Frontend Setup (React + Vite)

Open a **new terminal** (keep Flask running in the first terminal).

Navigate to the frontend directory:

```bash
cd src/frontend
```

Install dependencies:

```bash
npm install
```

If you don't have npm installed, download it from: https://nodejs.org/en/download

Start the development server:

```bash
npm run dev
```

The frontend will be available at: **http://localhost:5173**

### 4️⃣ Verify Connection

With both servers running:

1. Open your browser to `http://localhost:5173`
2. The frontend should load and communicate with the backend
3. You can also check `http://localhost:5050/api/health` to confirm the API is responding

---

## 🧪 Running Tests

The backend has a comprehensive test suite with **16 test files** covering unit tests, integration tests, and end-to-end tests.

### Prerequisites

Make sure you're in the backend directory with the virtual environment activated:

```bash
cd src/backend
source .venv/bin/activate  # or .venv\Scripts\Activate.ps1 on Windows
```

### Run All Tests

```bash
pytest
```

This will:
- Run all tests (excluding slow tests by default)
- Generate a coverage report in the terminal
- Create an HTML coverage report in `docs/coverage_html/`
- Create a test report in `docs/test_report.html`
- Log detailed test execution to `docs/test_execution.log`

### Run Specific Test Categories

Tests are organized with markers for different categories:

```bash
# Run only unit tests (fast, isolated)
pytest -m unit

# Run only integration tests (API endpoints)
pytest -m integration

# Run only end-to-end tests (full user journeys)
pytest -m e2e

# Run database-related tests
pytest -m database

# Include slow tests
pytest -m slow
```

### Run a Specific Test File

```bash
# Example: Run only authentication tests
pytest tests/test_auth.py

# Example: Run only streak tests
pytest tests/test_streaks.py
```

### Run a Specific Test Function

```bash
pytest tests/test_auth.py::test_register_success
```

### View Coverage Report

After running tests, open the HTML coverage report:

```bash
# macOS
open ../../docs/coverage_html/index.html

# Linux
xdg-open ../../docs/coverage_html/index.html

# Windows
start ../../docs/coverage_html/index.html
```

### Test Output Options

```bash
# Verbose output with detailed test names
pytest -v

# Show print statements during tests
pytest -s

# Stop on first failure
pytest -x

# Show local variables in tracebacks
pytest -l

# Run tests in parallel (requires pytest-xdist)
pytest -n auto
```

### Understanding Test Results

- ✅ **Green dots (.)**: Tests passed
- ❌ **Red F**: Tests failed
- ⚠️ **Yellow s**: Tests skipped
- **Coverage %**: Shows how much of your code is tested

### Frontend Tests

**Note**: The frontend currently does not have a test suite configured. To add tests in the future, you would typically use:
- **Jest** or **Vitest** for unit testing
- **React Testing Library** for component testing
- **Playwright** or **Cypress** for E2E testing

---

## 📚 Additional Resources

- **Flask Documentation**: https://flask.palletsprojects.com/
- **React Documentation**: https://react.dev/
- **Vite Documentation**: https://vitejs.dev/
- **Pytest Documentation**: https://docs.pytest.org/

---

## 🐛 Troubleshooting

### Backend won't start
- Ensure virtual environment is activated
- Check that all dependencies are installed: `pip install -r requirements.txt`
- Verify `.env` file exists and has correct values
- Check if port 5050 is already in use

### Frontend won't start
- Ensure npm is installed: `npm --version`
- Delete `node_modules` and reinstall: `rm -rf node_modules && npm install`
- Check if port 5173 is already in use

### Database connection errors
- Verify database credentials in `.env`
- Ensure you're connected to the university network or VPN
- Check that the database name is correct

### Tests failing
- Ensure you're running tests from `src/backend` directory
- Activate virtual environment before running tests
- Check that test database is accessible

---

## 👥 Team

**Project Team 13** - SE101 Fall 2025

For questions or issues, contact your team members or refer to the project documentation in the `docs/` directory.