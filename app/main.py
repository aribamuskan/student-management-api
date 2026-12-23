from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.config import settings
from app.database.connection import Base, engine
from app.models.student import Student
from app.api.routes.students import router as student_router


@asynccontextmanager
async def lifespan(app: FastAPI):

    # Create database tables
    Base.metadata.create_all(bind=engine)

    yield


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="A professional Student Management REST API",
    debug=settings.DEBUG,
    lifespan=lifespan
)


# Register Student Routes
app.include_router(
    student_router,
    prefix="/api/v1"
)


@app.get("/", tags=["Home"])
def home():
    return {
        "message": "Welcome to Student Management API",
        "status": "Running Successfully",
        "version": settings.APP_VERSION
    }


@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "healthy"
    }