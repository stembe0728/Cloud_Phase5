"""Main FastAPI application."""
import logging
from fastapi import FastAPI, HTTPException, status, Depends
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from app.database import init_db, check_db_connection, get_db
from app.schemas import HealthResponse, DatabaseHealthResponse
from app.routes.employees import router as employees_router

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title="Employee Management System",
    description="A RESTful API for managing employee information using FastAPI and TiDB Cloud",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# Add CORS middleware to allow requests from different origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def startup_event():
    """Initialize database on application startup."""
    logger.info("Application startup: Initializing database...")
    if init_db():
        logger.info("Database initialization completed")
    else:
        logger.warning("Database initialization failed - check your TiDB credentials")


@app.get(
    "/health",
    response_model=HealthResponse,
    summary="Application health check"
)
async def health_check():
    """
    Check if the application is running.
    
    **Returns:**
    - 200: Application is healthy
    """
    return HealthResponse(
        status="healthy",
        message="Employee Management System is running"
    )


@app.get(
    "/health/db",
    response_model=DatabaseHealthResponse,
    summary="Database connectivity check"
)
async def db_health_check():
    """
    Check if the database connection is healthy.
    
    **Returns:**
    - 200: Database connection status
    """
    result = check_db_connection()
    if result["connected"]:
        return DatabaseHealthResponse(
            connected=True,
            message="Database connection successful"
        )
    else:
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content={
                "connected": False,
                "message": result.get("message", "Database connection failed"),
                "error": result.get("error")
            }
        )


# Include employee routes
app.include_router(employees_router)


@app.get("/", tags=["root"])
async def root():
    """API root endpoint."""
    return {
        "message": "Employee Management System API",
        "docs": "/docs",
        "redoc": "/redoc"
    }


if __name__ == "__main__":
    import uvicorn
    from app.settings import settings
    
    uvicorn.run(
        app,
        host=settings.server_host,
        port=settings.server_port,
        reload=True
    )
