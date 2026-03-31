# AI Guidance & Engineering Standards for Feedback Flow

These rules must be immediately referenced by any AI agent prior to making code modifications to the `Feedback Flow` project.

## Core Directives

1. **Architecture & Boundaries**
   - **Backend**: Strict layered architecture. 
     - **Routes (`app/api/`)**: Only HTTP handlers (Flask). No business logic.
     - **Controllers (`app/controllers/`)**: Parse requests, execute Pydantic validators, format responses.
     - **Services (`app/services/`)**: Pure business logic (e.g., Sentiment classification).
     - **Repositories (`app/repositories/`)**: Abstract database actions. No SQL/SQLAlchemy logic outside this folder.
   - **Frontend**: Component-driven architecture using React (Vite) + TS.
     - **Separation of Concerns**: State is managed via explicit React hooks. API calls are isolated to `src/api/`.

2. **Interface Safety (Critical)**
   - **Backend Validation**: Any `POST`/`PUT`/`PATCH` endpoints MUST define a Pydantic model (`app/schemas/`) and validate the incoming request body.
   - **Frontend Validation**: All components must be strictly typed using TypeScript interfaces that mirror the backend schemas. Use `interface` and `type` extensively; avoid `any`.

3. **Simplicity and Predictability**
   - Prefer simple, readable loops over cryptic one-liners.
   - Do not obscure state modifications. If multiple statuses change, log the transition explicitly.

4. **Correctness & Tests**
   - New logic requires an automated test in either `tests/backend/` (pytest) or `tests/frontend/` (Vitest).

5. **Style Guidelines**
   - Use standard formats: `snake_case` for Python functions and variables; `PascalCase` for Python classes.
   - `camelCase` for TypeScript variables/functions; `PascalCase` for React components.
   - Avoid TailwindCSS. Ensure all customized styles reside in vanilla CSS files. Ensure high-quality UI aesthetics (glassmorphism/smooth interaction).
