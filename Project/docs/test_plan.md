# Test Plan: Gamified Self-Care Task Manager

**Project**: LifeXP - Daily Wellness Tracker  
**Version**: 2.0  
**Date**: December 2025  
**Team**: SE101 Team 13

---

## 1. Test Strategy

### 1.1 Testing Pyramid

```
       /\
      /E2E\        3 End-to-End Tests (User Journeys)
     /------\
    /  INT   \     13 Integration Tests (API Endpoints)
   /----------\
  /   UNIT     \   66 Unit Tests (Business Logic)
 /--------------\
```

### 1.2 Test Types

#### **Unit Tests** (66 tests)
- **Purpose**: Test individual functions and methods in isolation
- **Framework**: pytest
- **Coverage Target**: 70%+
- **Execution Time**: < 5 seconds
- **Examples**: XP calculations, streak logic, password hashing

#### **Integration Tests** (13 tests)
- **Purpose**: Test API endpoints with database interactions
- **Framework**: pytest + Flask test client
- **Coverage Target**: All critical API routes
- **Execution Time**: < 10 seconds
- **Examples**: Auth flows, task completion, leaderboard API

#### **End-to-End Tests** (3 tests)
- **Purpose**: Test complete user workflows
- **Framework**: pytest + Flask test client
- **Execution Time**: < 15 seconds
- **Examples**: New user journey, returning user, competitive scenarios

---

## 2. Test Cases

### 2.1 Unit Tests (66 tests)

#### Authentication & User Management (4 tests)
| Test ID | Description | Priority | Status |
|---------|-------------|----------|--------|
| AUTH-001 | Password hashing consistency | High | ✅ Implemented |
| AUTH-002 | User creation with valid data | Critical | ✅ Implemented |
| AUTH-003 | Username validation (alphanumeric) | High | ✅ Implemented |
| AUTH-004 | User string representation | Low | ✅ Implemented |

#### Task Management (10 tests)
| Test ID | Description | Priority | Status |
|---------|-------------|----------|--------|
| TASK-001 | All tasks are defined in config | Critical | ✅ Implemented |
| TASK-002 | Task structure validation | High | ✅ Implemented |
| TASK-003 | Category XP distribution | High | ✅ Implemented |
| TASK-004 | XP progression between levels | High | ✅ Implemented |
| TASK-005 | Level calculation from XP | High | ✅ Implemented |
| TASK-006 | Rank tier calculation | High | ✅ Implemented |
| TASK-007 | Current level XP range | High | ✅ Implemented |
| TASK-008 | Task definition retrieval | High | ✅ Implemented |
| TASK-009 | Category names mapping | Low | ✅ Implemented |
| TASK-010 | Task cooldown variability | Low | ✅ Implemented |

#### Streak System (12 tests)
| Test ID | Description | Priority | Status |
|---------|-------------|----------|--------|
| STREAK-001 | Streak starts at first task completion | Critical | ✅ Implemented |
| STREAK-002 | Streak persists on same day completion | High | ✅ Implemented |
| STREAK-003 | Streak increments on consecutive day completion | High | ✅ Implemented |
| STREAK-004 | Streak resets after 2 days of inactivity | High | ✅ Implemented |
| STREAK-005 | Long streaks calculate correctly | High | ✅ Implemented |
| STREAK-006 | Independent streaks for each task | High | ✅ Implemented |
| STREAK-007 | Streaks persist across sessions | High | ✅ Implemented |
| STREAK-008 | Expired streaks do not count towards max streak | High | ✅ Implemented |
| STREAK-009 | Max streak calculation is accurate | High | ✅ Implemented |
| STREAK-010 | Leaderboard sorts by max streak correctly | High | ✅ Implemented |
| STREAK-011 | Streak bonus progression is correct | High | ✅ Implemented |
| STREAK-012 | Task streak increments correctly | High | ✅ Implemented |

#### XP & Leveling System (13 tests)
| Test ID | Description | Priority | Status |
|---------|-------------|----------|--------|
| XP-001 | User initial state has correct XP values | Critical | ✅ Implemented |
| XP-002 | Completing a task awards correct XP | Critical | ✅ Implemented |
| XP-003 | Level progression is accurate | High | ✅ Implemented |
| XP-004 | Rank tier progression is accurate | High | ✅ Implemented |
| XP-005 | Category XP tracking is accurate | High | ✅ Implemented |
| XP-006 | Streak bonus XP is awarded correctly | High | ✅ Implemented |
| XP-007 | Task state updates after completion | High | ✅ Implemented |
| XP-008 | Multiple task completions in one go work correctly | High | ✅ Implemented |
| XP-009 | High XP tasks are handled correctly | High | ✅ Implemented |
| XP-010 | Rank progress information is accurate | High | ✅ Implemented |
| XP-011 | XP persistence is simulated correctly | Low | ✅ Implemented |
| XP-012 | Task definitions match config | Low | ✅ Implemented |
| XP-013 | User level calculation from XP is correct | Low | ✅ Implemented |

#### Rank System (3 tests)
| Test ID | Description | Priority | Status |
|---------|-------------|----------|--------|
| RANK-001 | Rank calculation is based on level | Critical | ✅ Implemented |
| RANK-002 | Rank is capped at 30 | High | ✅ Implemented |
| RANK-003 | Rank tier corresponds to correct XP range | High | ✅ Implemented |

#### Leaderboard (3 tests)
| Test ID | Description | Priority | Status |
|---------|-------------|----------|--------|
| LB-001 | Leaderboard sorting is correct | Critical | ✅ Implemented |
| LB-002 | Tiebreaker uses max streak correctly | High | ✅ Implemented |
| LB-003 | Max streak property is calculated | High | ✅ Implemented |

#### Profile Section (3 tests)
| Test ID | Description | Priority | Status |
|---------|-------------|----------|--------|
| PROFILE-001 | Profile section shows correct user info | Critical | ✅ Implemented |
| PROFILE-002 | Profile section shows correct XP progress | High | ✅ Implemented |
| PROFILE-003 | Profile section shows correct task states | High | ✅ Implemented |

---

### 2.2 Integration Tests (13 tests)

| Test ID | Description | Priority | Status |
|---------|-------------|----------|--------|
| INT-001 | POST /api/auth/signup - Valid credentials | Critical | ✅ Implemented |
| INT-002 | POST /api/auth/signup - Duplicate username | Critical | ✅ Implemented |
| INT-003 | POST /api/auth/signup - Invalid password | High | ✅ Implemented |
| INT-004 | POST /api/auth/login - Valid credentials | Critical | ✅ Implemented |
| INT-005 | POST /api/auth/login - Invalid credentials | Critical | ✅ Implemented |
| INT-006 | POST /api/auth/logout - Clear session | High | ✅ Implemented |
| INT-007 | GET /api/auth/me - Authenticated user | High | ✅ Implemented |
| INT-008 | GET /api/auth/me - Unauthorized | High | ✅ Implemented |
| INT-009 | GET /api/tasks/list - Return all 31 tasks | Critical | ✅ Implemented |
| INT-010 | POST /api/tasks/complete - Valid task | Critical | ✅ Implemented |
| INT-011 | POST /api/tasks/complete - Cooldown enforcement | Critical | ✅ Implemented |
| INT-012 | POST /api/tasks/complete - Invalid task ID | High | ✅ Implemented |
| INT-013 | GET /api/leaderboard/ - Valid response structure | High | ✅ Implemented |
| INT-014 | GET /api/leaderboard/ - User ranking | High | ✅ Implemented |
| INT-015 | GET /api/health - Health check | Medium | ✅ Implemented |

---

### 2.3 End-to-End Tests (3 tests)

| Test ID | Description | Priority | Status |
|---------|-------------|----------|--------|
| E2E-001 | New user complete journey (signup → tasks → profile) | Critical | ✅ Implemented |
| E2E-002 | Returning user journey (login → continue → logout) | Critical | ✅ Implemented |
| E2E-003 | Competitive users (multiple users → leaderboard) | High | ✅ Implemented |
| E2E-004 | Streak building over multiple sessions | High | ⏳ Planned |

---

## 3. Test Execution Strategy

### 3.1 Test Suite Organization

```
tests/
├── Unit Tests (66)
│   ├── test_auth.py (4 tests)
│   ├── test_task_config.py (10 tests)
│   ├── test_xp_system.py (13 tests)
│   ├── test_streaks.py (7 tests)
│   ├── test_expired_streaks.py (5 tests)
│   ├── test_cooldown.py (4 tests)
│   ├── test_leaderboard.py (3 tests)
│   ├── test_category_xp.py (4 tests)
│   ├── test_database.py (4 tests)
│   ├── test_schemas.py (8 tests)
│   ├── test_health.py (1 test)
│   └── test_max_streak.py (3 tests)
│
├── Integration Tests (13)
│   ├── test_integration_auth.py (7 tests)
│   ├── test_integration_tasks.py (4 tests)
│   └── test_integration_leaderboard.py (2 tests)
│
└── E2E Tests (3)
    └── test_e2e_user_journey.py (3 tests)
```

### 3.2 Test Execution Commands

#### Run All Tests (82 tests)
```bash
cd src/backend
pytest tests/ -v --html=../../docs/test_report.html --self-contained-html --cov=. --cov-report=html:../../docs/coverage_html --cov-report=term-missing
```

#### Run by Test Type
```bash
# Unit tests only (fast)
pytest tests/ -v -m "not integration and not e2e"

# Integration tests only
pytest tests/test_integration_*.py -v

# E2E tests only
pytest tests/test_e2e_*.py -v

# All integration + E2E
pytest tests/ -v -m "integration or e2e"
```

#### Run by Category
```bash
# Auth tests (unit + integration)
pytest tests/test_auth.py tests/test_integration_auth.py -v

# Task tests (unit + integration)
pytest tests/test_*task*.py tests/test_integration_tasks.py -v

# All leaderboard tests
pytest tests/test_*leaderboard*.py -v
```

### 3.3 Continuous Integration

```yaml
# .github/workflows/test.yml (planned)
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Run Unit Tests
        run: pytest tests/ -m "not integration and not e2e"
      - name: Run Integration Tests
        run: pytest tests/ -m "integration"
      - name: Generate Coverage
        run: pytest tests/ --cov --cov-report=html
```

---

## 4. Test Coverage Goals

### 4.1 Coverage Targets by Module

| Module Type | Target Coverage | Actual Coverage | Status |
|-------------|----------------|-----------------|--------|
| **Business Logic** | 90%+ | 96% | ✅ Exceeded |
| **Data Models** | 90%+ | 96% | ✅ Exceeded |
| **Task Configuration** | 100% | 100% | ✅ Perfect |
| **API Routes** | 60%+ | 69-88% | ✅ Exceeded |
| **Overall Project** | **70%+** | **85%** | ✅ **TARGET EXCEEDED** |

### 4.2 Coverage by Test Type

| Test Type | Coverage Contribution | Test Count |
|-----------|----------------------|------------|
| Unit Tests | ~60% | 66 |
| Integration Tests | ~21% | 13 |
| E2E Tests | ~4% | 3 |
| **Total** | **~85%** | **82** |

---

## 5. Logging Implementation

### 5.1 Logger Configuration

**Location**: `src/backend/logger.py`

**Features**:
- Centralized logging configuration
- File logging to `src/backend/logs/backend.log`
- Console logging for development
- Configurable log levels (DEBUG, INFO, WARNING, ERROR, CRITICAL)
- Structured log format with timestamps

**Log Format**:
```
YYYY-MM-DD HH:MM:SS [LEVEL] module: message
```

### 5.2 Logging Coverage

✅ **Implemented Logging**:
- Authentication events (signup, login, logout)
- Task completions with XP/streak tracking
- Database initialization
- Error conditions with stack traces
- Validation failures
- Cooldown enforcement warnings
- API endpoint access

### 5.3 Log Files

1. **Application Runtime Log**
   - Path: `src/backend/logs/backend.log`
   - Mode: Append
   - Level: INFO (production), DEBUG (development)
   - Rotation: Manual (consider implementing log rotation)

2. **Test Execution Log**
   - Path: `docs/test_execution.log`
   - Mode: Append
   - Level: DEBUG
   - Generated by: pytest

---

## 6. Test Data Management

### 6.1 Test User Cleanup

All integration and E2E tests use fixtures to:
- Create test users before tests
- Clean up test users after tests
- Prevent database pollution

```python
@pytest.fixture
def clean_test_user():
    # Setup: Clean before test
    # Yield: Run test
    # Teardown: Clean after test
```

### 6.2 Test Database

- Uses same database as development
- Tests are isolated via transactions
- Automatic rollback after each test (planned)

---

## 7. Bug Tracking

### 7.1 Resolved Issues

| ID | Description | Status |
|----|-------------|--------|
| BUG-001 | Countdown timer reset on tab switch | ✅ FIXED |
| BUG-002 | User creation level calculation with None XP | ✅ FIXED |
| BUG-003 | Leaderboard tie-breaking with expired streaks | ✅ FIXED |
| BUG-004 | Leaderboard authentication requirement | ✅ FIXED |
| BUG-005 | Cooldown status code expectation | ✅ FIXED |

### 7.2 Current Status

- ✅ Zero known critical bugs
- ✅ Zero known high-priority bugs
- ✅ All tests passing (82/82)
- ✅ 85% code coverage achieved

---

## 8. Test Deliverables

### ✅ Completed
- ✅ Unit test suite (66 tests)
- ✅ Integration test suite (13 tests)
- ✅ E2E test suite (3 tests)
- ✅ Centralized logging system
- ✅ Test execution logs
- ✅ HTML test report
- ✅ Coverage report (85%)
- ✅ Automated test markers
- ✅ Test documentation
- ✅ Test plan document
- ✅ Test report document

### ⏳ Future Enhancements
- Frontend component tests (React Testing Library)
- CI/CD pipeline integration (GitHub Actions)
- Performance benchmarks
- Visual regression tests
- Load testing

---

## 9. Success Criteria

### ✅ All Criteria Exceeded

| Criteria | Target | Actual | Status |
|----------|--------|--------|--------|
| Overall Coverage | 70%+ | 85% | ✅ EXCEEDED |
| Unit Tests | 60+ | 66 | ✅ PASS |
| Integration Tests | 10+ | 13 | ✅ PASS |
| E2E Tests | 3+ | 3 | ✅ PASS |
| Test Pass Rate | 100% | 100% | ✅ PERFECT |
| Critical Bugs | 0 | 0 | ✅ PERFECT |
| Logging Implementation | Yes | Yes | ✅ COMPLETE |

---

## 10. Test Execution Schedule

| Phase | Tests | Frequency | Duration |
|-------|-------|-----------|----------|
| Pre-commit | Unit | Every commit | ~5s |
| Pre-push | Unit + Integration | Every push | ~15s |
| PR Review | All tests | Every PR | ~25s |
| Release | All + Manual QA | Before release | ~30s |

---

## Appendix A: Running Tests

### Full Test Suite with All Reports
```bash
cd project_team_13/Project/src/backend

pytest tests/ -v \
  --html=../../docs/test_report.html \
  --self-contained-html \
  --cov=. \
  --cov-report=html:../../docs/coverage_html \
  --cov-report=term-missing \
  --tb=short
```

### Quick Test (Unit Only)
```bash
pytest tests/ -v -m "not integration and not e2e"
```

### With Live Logging
```bash
pytest tests/ -v --log-cli-level=DEBUG
```

### Run Specific Test Files
```bash
# Authentication tests
pytest tests/test_auth.py tests/test_integration_auth.py -v

# XP and streak tests
pytest tests/test_xp_system.py tests/test_streaks.py -v

# All integration tests
pytest tests/test_integration_*.py -v
```

---

## Appendix B: Test Markers

```python
@pytest.mark.unit        # Fast, isolated unit tests
@pytest.mark.integration # API endpoint tests
@pytest.mark.e2e        # Full user journey tests
@pytest.mark.slow       # Tests taking > 1 second
@pytest.mark.database   # Tests requiring DB
```

---

## Appendix C: Logging Best Practices

### Log Level Guidelines

- **DEBUG**: Detailed information for diagnosing problems
  - Example: `logger.debug(f"User {user_id} attempting task {task_id}")`

- **INFO**: General informational messages
  - Example: `logger.info(f"✅ User '{username}' logged in successfully")`

- **WARNING**: Warning messages for potential issues
  - Example: `logger.warning(f"Task {task_id} completion blocked: {cooldown}s remaining")`

- **ERROR**: Error messages for serious problems
  - Example: `logger.error(f"Database error: {str(e)}", exc_info=True)`

- **CRITICAL**: Critical errors that may cause application failure
  - Example: `logger.critical(f"Database connection lost")`

### Sample Log Output

```log
2024-12-15 22:17:36 [INFO] backend: ==================================================
2024-12-15 22:17:36 [INFO] backend: Initializing database...
2024-12-15 22:17:36 [INFO] backend: ✅ Database initialized successfully!
2024-12-15 22:17:38 [INFO] routes.auth: Signup attempt initiated
2024-12-15 22:17:38 [INFO] routes.auth: ✅ User 'e2e_user' (ID: 38) created
2024-12-15 22:17:38 [INFO] routes.tasks: Task completion attempt
2024-12-15 22:17:38 [INFO] routes.tasks: ✅ User completed task 1, earned 5 XP, streak: 1
2024-12-15 22:17:43 [WARNING] routes.tasks: Task 16 blocked: 3599.96s cooldown remaining
```

---

**Test Plan Version**: 2.0  
**Last Updated**: December 2025  
**Project**: LifeXP - Daily Wellness Tracker  
**Next Review**: After sprint completion  
**Status**: ✅ **COMPLETE & CURRENT**

---