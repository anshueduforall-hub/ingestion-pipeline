from fastapi import APIRouter, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.api.v1.dependencies import get_db_session

router = APIRouter(prefix="/job", tags=["Jobs"])


@router.get("/{job_id}")
async def get_job(job_id: str, db: AsyncIOMotorDatabase = Depends(get_db_session)):
    job = await db["jobs"].find_one({"_id": job_id})
    if not job:
        return {"error": "Job not found"}, 404
    job["id"] = job.pop("_id")
    return job


@router.get("")
async def list_jobs(db: AsyncIOMotorDatabase = Depends(get_db_session)):
    cursor = db["jobs"].find().sort("created_at", -1).limit(50)
    jobs = await cursor.to_list(length=50)
    for j in jobs:
        j["id"] = j.pop("_id")
    return {"jobs": jobs}
