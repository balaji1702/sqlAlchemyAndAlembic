import os
from typing import Optional
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from app.config import settings

# /Users/balaji/transformation/sqlAlchemyAndAlembic/app/connection_testing.py


def test_sql_connection(db_url: str) -> str:
    """
    Connect to the database at db_url and run "SELECT version();".
    Returns the version string on success. Raises RuntimeError on failure.
    """
    engine = create_engine(db_url, future=True, pool_pre_ping=True)
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT version();"))
            # Try scalar() (first column of first row). Fallback to fetching row.
            version = result.scalar()
            if version is None:
                row = result.fetchone()
                version = row[0] if row else ""
            return str(version)
    except SQLAlchemyError as exc:
        raise RuntimeError(f"SQL connection test failed: {exc}") from exc
    finally:
        engine.dispose()


if __name__ == "__main__":
    # Example usage: set DATABASE_URL env var or enter interactively
    db_url = settings.DATABASE_URL
    try:
        print(test_sql_connection(db_url))
    except Exception as e:
        print(f"ERROR: {e}")
        raise SystemExit(1)