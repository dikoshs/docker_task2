# Layered FastAPI

    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements-dev.txt
    pytest
    uvicorn app.main:app --reload    # http://127.0.0.1:8000/docs
