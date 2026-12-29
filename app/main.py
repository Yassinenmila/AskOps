
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.database import engine

from app.models.auth.router import router as auth_router
from app.models.users.router import router as users_router
from app.models.queries.router import router as queries_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("AskOps API started")

    yield

    await engine.dispose()
    print("AskOps API stopped")


app = FastAPI(
    title="AskOps API",
    description="AI-powered IT Support Assistant",
    version="1.0.0",
    docs_url="/swagger",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    lifespan=lifespan
)


# API ROUTERS
app.include_router(
    auth_router,
    prefix="/api/v1"
)

app.include_router(
    users_router,
    prefix="/api/v1"
)

app.include_router(
    queries_router,
    prefix="/api/v1"
)


@app.get("/", tags=["Health"])
async def root():
    return {
        "message": "Welcome to AskOps API",
        "status": "running"
    }


@app.get("/health", tags=["Health"])
async def health():
    return {
        "status": "healthy"
    }
