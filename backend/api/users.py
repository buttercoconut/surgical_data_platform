"""
API for users.
"""
from fastapi import APIRouter, HTTPException
from typing import List
from ..core.models import User

router = APIRouter()

_users: List[User] = []

@router.get("/", response_model=List[User])
async def list_users():
    return _users

@router.post("/", response_model=User)
async def create_user(user: User):
    _users.append(user)
    return user
