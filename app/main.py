"""FastAPI entry point. Start using uvicorn app.main:app."""
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from app.config import FRONTEND
from app.db.seed import initialize
from app.errors import DomainError
from app.routers import guests, rsvps, vendors, budget, seating, events, dashboard

@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize()
    yield

app = FastAPI(title="Shaadi.dev Wedding Planner", version="1.0.0", lifespan=lifespan)
for module in (guests, rsvps, vendors, budget, seating, events, dashboard):
    app.include_router(module.router)

@app.exception_handler(DomainError)
def domain_error(request: Request, exc: DomainError):
    return JSONResponse(status_code=exc.status, content={"detail": str(exc)})

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/", include_in_schema=False)
def home():
    return FileResponse(FRONTEND / "index.html")

app.mount("/static", StaticFiles(directory=FRONTEND), name="static")
