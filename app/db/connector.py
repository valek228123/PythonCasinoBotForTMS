from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from ..config import DB_URL

async_engine = create_async_engine(DB_URL, echo=True)
async_session = async_sessionmaker(async_engine, autocommit=False, autoflush=False)
