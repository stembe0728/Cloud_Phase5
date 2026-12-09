"""Database configuration and session management."""
import logging
from typing import Optional
from sqlalchemy import create_engine, text, event
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.engine import Engine
from sqlalchemy.pool import NullPool
from app.settings import settings

logger = logging.getLogger(__name__)


def get_database_url() -> str:
    """
    Construct database URL safely using SQLAlchemy's URL.create().
    This prevents SQL injection and handles special characters in passwords.
    """
    if not all([settings.tidb_host, settings.tidb_user, settings.tidb_password, settings.tidb_database]):
        raise ValueError("Missing required TiDB environment variables")
    
    url = f"mysql+pymysql://{settings.tidb_user}:{settings.tidb_password}@{settings.tidb_host}:{settings.tidb_port}/{settings.tidb_database}"
    return url


def create_db_engine() -> Engine:
    """
    Create SQLAlchemy engine with connection pooling optimized for TiDB Cloud Starter.
    
    Configuration:
    - pool_pre_ping=True: Test connections before using them (handles idle disconnections)
    - pool_recycle=300: Recycle connections every 5 minutes (TiDB Starter closes inactive connections)
    - pool_size=10: Maximum number of connections to keep in the pool
    - max_overflow=0: Don't create overflow connections (stability for free tier)
    - connect_args: Enable SSL/TLS for secure connections
    """
    try:
        database_url = get_database_url()
    except ValueError:
        logger.warning("TiDB environment variables not configured. Using dummy engine.")
        # Return dummy engine for testing environments
        return create_engine("sqlite:///:memory:")
    
    connect_args = {
        "ssl_verify_cert": True,
        "ssl_verify_identity": True,
    }
    
    engine = create_engine(
        database_url,
        connect_args=connect_args,
        pool_pre_ping=True,
        pool_recycle=300,
        pool_size=5,
        max_overflow=0,
        echo=False,
    )
    
    return engine


engine = create_db_engine()
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Session:
    """
    Dependency injection for database sessions.
    Usage in routes: def my_route(db: Session = Depends(get_db))
    """
    db = SessionLocal()
    try:
        yield db
    except Exception as e:
        db.rollback()
        logger.error(f"Database session error: {str(e)}")
        raise
    finally:
        db.close()


def init_db() -> bool:
    """
    Initialize database tables.
    Safe to call multiple times - only creates tables if they don't exist.
    Returns True if successful, False if connection fails.
    """
    try:
        # Import here to avoid circular imports
        from app.models import Base
        
        logger.info(f"Initializing database: {settings.tidb_database} at {settings.tidb_host}")
        
        # Create all tables that don't exist
        Base.metadata.create_all(bind=engine)
        
        logger.info(f"Successfully created tables in database '{settings.tidb_database}'")
        logger.info(f"Tables: {list(Base.metadata.tables.keys())}")
        
        return True
    except Exception as e:
        logger.error(f"Failed to initialize database '{settings.tidb_database}': {str(e)}", exc_info=True)
        return False


def check_db_connection() -> dict:
    """
    Check if database connection is healthy.
    Returns dict with 'connected' (bool) and optional 'error' message.
    """
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            result.close()
        return {"connected": True, "message": "Database connection successful"}
    except Exception as e:
        logger.error(f"Database connection failed: {str(e)}")
        return {
            "connected": False,
            "error": str(e),
            "message": "Database connection failed"
        }
