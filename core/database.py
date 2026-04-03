from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import  sessionmaker, declarative_base
from core.config import settings


engine = create_async_engine(
    settings.DATABASE_URL
)
async_local_engine = sessionmaker(
    bind = engine,
    class_=AsyncSession,
    expire_on_commit=False
)

base = declarative_base()

async def get_db():
    async with async_local_engine() as engine:
        yield engine