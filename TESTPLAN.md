# TestPlan.md

## 1. Test Strategy
Our testing approach leverages layered testing aligned with the architecture pattern. We will employ unit tests for individual functions and methods, integration tests for API endpoints and database interactions, and end-to-end (E2E) tests to simulate real user workflows. We will utilize pytest for test execution, with fixtures to setup test data, and a test database environment. Tests will validate JSON payloads, authentication via JWT tokens, status codes, and proper database state changes. Mocking external dependencies is avoided to ensure realistic testing.

## 2. Test Levels

### Unit Tests
- Test `create_task()` method in `services/tasks.py`:
  - Verify task object creation with valid data.
  - Check validation errors for missing `title` or `due_date`.
- Test `decode_jwt` utility:
  - Validate correct token decoding.
  - Handle invalid or expired tokens.

### Integration Tests
- Test POST `/tasks/` endpoint:
  - Send request with valid JWT and payload `{ "title": "Test Task", "description": "Testing", "due_date": "2023-12-31" }`.
  - Expect 201 Created and task inserted into database.
- Test GET `/tasks/` endpoint:
  - With valid token, ensure list returns correct tasks.
- Test POST `/auth/login`:
  - With valid credentials, expect JWT token.
- Test PUT `/tasks/{task_id}`:
  - Update a task and verify database update.
- Test DELETE `/tasks/{task_id}`:
  - Verify task deletion reflects in database.

### E2E Tests
- User login, obtain JWT token, create a task, verify task appears in list, update task, delete task, and verify deletion.
- Validate unauthorized access denied for protected routes.
- Check token expiration handling by waiting for token expiry or using invalid token.
- Simulate multiple users, verify data isolation.
- Confirm JWT token refresh workflow if implemented.

## 3. Test Cases Table

| ID  | Test Case                                                      | Type           | Priority | Expected Result                                              |
|-----|----------------------------------------------------------------|----------------|----------|--------------------------------------------------------------|
| TC01 | Register a new user via POST `/auth/register` with valid data| Integration    | High     | 201 Created, user exists in database                         |
| TC02 | Login with valid credentials via POST `/auth/login`             | Integration    | High     | 200 OK, returns valid JWT token                              |
| TC03 | Create a task with POST `/tasks/` with auth token               | Integration    | High     | 201 Created, task stored with correct title and due_date     |
| TC04 | Fetch all tasks via GET `/tasks/` with valid token              | Integration    | Medium   | 200 OK with list of tasks                                    |
| TC05 | Update a task via PUT `/tasks/{task_id}` with valid data        | Integration    | Medium   | 200 OK, task reflects updates                                |
| TC06 | Delete a task via DELETE `/tasks/{task_id}`                     | Integration    | High     | 204 No Content, task removed from database                   |
| TC07 | Access `/tasks/` without token                                   | E2E           | High     | 401 Unauthorized                                              |
| TC08 | Attempt task creation with expired JWT                           | E2E           | High     | 401 Unauthorized, token expired error                        |
| TC09 | Complete user flow: register, login, create, update, delete task| E2E           | Critical | All steps succeed, database reflects changes                |
| TC10 | Request with invalid JWT token                                   | E2E           | High     | 401 Unauthorized                                             |

## 4. Edge Cases
- Submitting a task with a `due_date` in the past.
- Creating a task with an extremely long title (>255 characters).
- Sending malformed JSON payloads to `/tasks/`.
- Using an invalid or malformed JWT token in headers.
- Updating a task that has been already deleted.

## 5. Test Data Requirements
- Seed user(s) with known credentials (e.g., username: testuser, password: testpass).
- Seed initial tasks for authenticated users.
- Environment variables configured for test database connection (`TEST_DB_URL`) and secret keys (`JWT_SECRET`).
- Fixtures to reset database state before each test.

## 6. Tools & Setup
- **pytest**: `pip install pytest pytest-asyncio`
- **httpx** for async HTTP requests: `pip install httpx`
- **FastAPI test client**: `from fastapi.testclient import TestClient`
- **Database Setup**:
  - Use a dedicated test database (`pytest --db-test`)
  - Migration scripts for resetting schema before tests (`alembic downgrade head; alembic upgrade head`)
- **Environment variables**:
  - `export TEST_DB_URL=postgresql://user:password@localhost/test_db`
  - `export JWT_SECRET='your_test_secret'`
- **Makefile commands**:
  - `make test` for running all tests
  - `make reset-db` to reset database schema
  - `make run-tests` to execute pytest with necessary env vars

**Note:** Ensure test environment uses `PYTEST_ARGS="--disable-warnings"` and that the database is cleaned before each test run.