# Feedback Flow

An AI-Assisted Customer Feedback Management tool built for the software engineering internship assessment. It automatically categorizes and performs sentiment analysis on incoming feedback.

## Key Technical Decisions

### Architecture & Structure
The project is explicitly divided into two domains: `frontend/` and `backend/`. This ensures a clear separation of concerns.
- **Backend (Python/Flask)** follows a strict layered architecture (`routes` -> `controllers/schemas` -> `services` -> `repositories`). This ensures *Change Resilience*. For instance, swapping SQLite for PostgreSQL requires zero changes to the service logic or routes.
- **Frontend (React/Vite)** utilizes a component-driven structure with isolated API services.

### Simplicity
- Complex interactions and "clever" one-liners are avoided in favor of explicit, readable functions.
- Relies on built-in tools like `sqlite3` through SQLAlchemy rather than heavy external databases (reducing setup friction).

### Correctness & Interface Safety
- **Backend via Pydantic**: Every incoming POST/PATCH payload is validated by Pydantic schemas. It is impossible to submit feedback that violates our constraints (e.g., feedback text must be >=10 chars).
- **Frontend via TypeScript**: End-to-end type safety mapping the Pydantic schemas reduces undefined runtime errors.

### Verification & Observability
- **Tests**: A comprehensive `pytest` suite is included to prove the application behaves correctly under normal and edge conditions.
- **Observability**: `structlog` is utilized to emit structured logs that are easy for both humans to read during dev, and machines to parse in production.

### AI Guidance & Usage
- A strict `ai_guidance.md` file defines architectural rules for AI agents modifying the repository.
- A "Mock AI" layer simulates LLM prompt categorization to ensure the app can be evaluated effortlessly without requiring external API keys.

## Quick Start
1. **Start Backend**
   ```bash
   cd backend
   python -m venv .venv
   .\.venv\Scripts\Activate
   pip install -r requirements.txt
   python -m app.main
   ```
2. **Start Frontend**
   ```bash
   cd frontend
   npm install
   npm run dev
   ```
