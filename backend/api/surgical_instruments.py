"""
API for surgical instruments.
"""
from fastapi import APIRouter, HTTPException
from typing import List
from ..core.models import SurgicalInstrument

router = APIRouter()

# In-memory store for demo
_instruments: List[SurgicalInstrument] = []

@router.get("/", response_model=List[SurgicalInstrument])
async def list_instruments():
    return _instruments

@router.post("/", response_model=SurgicalInstrument)
async def create_instrument(instr: SurgicalInstrument):
    _instruments.append(instr)
    return instr
