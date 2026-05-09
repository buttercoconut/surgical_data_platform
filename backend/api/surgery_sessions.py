"""
API for surgery sessions.
"""
from fastapi import APIRouter, HTTPException
from typing import List
from ..core.models import SurgerySession

router = APIRouter()

_sessions: List[SurgerySession] = []

@router.get("/", response_model=List[SurgerySession])
async def list_sessions():
    return _sessions

@router.post("/", response_model=SurgerySession)
async def create_session(session: SurgerySession):
    _sessions.append(session)
    return session
