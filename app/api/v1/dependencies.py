from fastapi import Depends
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.db.session import get_db


async def get_db_session(db: AsyncIOMotorDatabase = Depends(get_db)) -> AsyncIOMotorDatabase:
    return db
