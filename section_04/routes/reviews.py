from fastapi import APIRouter
from sqlmodel import  Session, select, func
from models import Review, ReviewCreated,ReviewUpdate,ReviewRead

router= APIRouter(prefix="/review", tags=["reviews"])

# @router.post("/")
