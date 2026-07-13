from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase

from app.config import settings

client: AsyncIOMotorClient | None = None


async def connect_db():
    global client
    client = AsyncIOMotorClient(settings.mongodb_uri)


async def disconnect_db():
    global client
    if client:
        client.close()
        client = None


def get_db() -> AsyncIOMotorDatabase:
    return client[settings.mongodb_db_name]
