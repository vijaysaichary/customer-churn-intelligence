"""Entry point of the backend API."""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database.connection import Base, engine
from app.routes import customers


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Run at startup: create any missing tables."""
    # Importing the router also imported the Customer model, so it is known here.
    # This never changes existing tables; Alembic will handle that later.
    Base.metadata.create_all(engine)
    yield


# The application object. Uvicorn (the web server) looks for this variable.
app = FastAPI(
    title="Customer Intelligence & Churn Prediction Platform",
    version="0.1.0",
    lifespan=lifespan,
)

# Add the customer endpoints to the application.
app.include_router(customers.router)


@app.get("/")
def read_root():
    """Return a welcome message."""
    return {
        "message": "Welcome to the Customer Intelligence & Churn Prediction Platform API"
    }


@app.get("/health")
def health_check():
    """Report that the application is running."""
    return {"status": "healthy"}
