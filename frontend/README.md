# Prism AI frontend

The supplied dashboard was retained as `index.html`. Its API base URL is centralized in the `data-api-base-url` attribute on the root HTML element and is set to `http://127.0.0.1:8000` for local development. To deploy separately, replace that single value with the deployed backend origin, for example `https://api.example.com`.

For local development, run the FastAPI backend from the project root:

    uvicorn backend.app:app --reload --port 8000

Serve this frontend from one of the CORS-enabled local origins:

    cd frontend
    python -m http.server 5500

Then open `http://127.0.0.1:5500`. The **Analyze Prompt** button sends `POST /audit`; the dashboard renders the returned security audit. **View Documentation** opens `/docs`, and the copy icon copies the improved prompt locally.
