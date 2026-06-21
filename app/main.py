from fastapi import FastAPI

from app.core.database import Base, engine
from app.models import models  # noqa: F401  imported so the tables get registered
from app.router.router import api_router

# Create any missing tables on startup. Great for learning/dev; in real
# production you'd manage schema changes with a migration tool like Alembic.
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Blog API")

app.include_router(api_router)


@app.get("/health", tags=["health"])
def health():
    """Simple liveness check — returns 200 if the app is running."""
    return {"status": "ok"}
