"""
FastAPI application entry point.
"""
from fastapi import FastAPI
from .api import surgical_instruments, surgery_sessions, users
from .database.database import init_models

app = FastAPI(title="Surgical Data Platform API")

app.include_router(surgical_instruments.router)
app.include_router(surgery_sessions.router)
app.include_router(users.router)

@app.on_event("startup")
async def startup_event():
    await init_models()

@app.get("/")
async def root():
    return {"message": "Welcome to the Surgical Data Platform API"}
