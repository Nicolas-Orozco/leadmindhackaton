from sqlmodel import SQLModel
from sqlalchemy.ext.asyncio.engine import create_async_engine
from sqlmodel.ext.asyncio.session import AsyncSession
from typing import AsyncGenerator
from app.core.pydantic_settings import settings

engine = create_async_engine(url=settings.MAIN_DATABASE_URL, echo=False)

async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSession(engine) as session:
        yield session

async def execute_engine():
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)