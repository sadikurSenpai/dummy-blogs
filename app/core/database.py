from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import settings

# The engine owns a pool of connections to MySQL. Create it once, reuse it.
# pool_pre_ping checks a connection is still alive before handing it out.
engine = create_engine(settings.database_url, echo=True, pool_pre_ping=True)

# A factory for Session objects. Each Session is one "conversation" with the DB.
SessionLocal = sessionmaker(bind=engine, autoflush=False)


class Base(DeclarativeBase):
    """Every ORM model inherits from this. It collects the table definitions."""


def get_db():
    """FastAPI dependency: open a session for one request, always close it after."""
    db: Session = SessionLocal()
    try:
        yield db
    finally:
        db.close()
