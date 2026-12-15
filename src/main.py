from contextlib import asynccontextmanager

from fastapi import FastAPI
import uvicorn

from controllers.LLMController import LLMController
from helper.config import get_settings
from routers.base import base
from routers.inputs import input as inputs_router



from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.engine import URL


app_settings = get_settings()

@asynccontextmanager
async def lifespan(app: FastAPI):

    postgres_conn = URL.create(
        "postgresql+asyncpg",
        username=app_settings.POSTGRES_USER,
        password=app_settings.POSTGRES_PASSWORD,
        host=app_settings.POSTGRES_HOST,
        port=app_settings.POSTGRES_PORT,
        database=app_settings.POSTGRES_DB,
    )

    app.state.db_engine=create_async_engine(postgres_conn,pool_pre_ping=True) # create database connection only once (ping)

    app.state.db_client = async_sessionmaker( 
        app.state.db_engine, expire_on_commit=False
            )   # produces new async database sessions on demand
    
    app.state.llm_client = LLMController.load_groqclient(
        groq_api=app_settings.GROQ_API_KEY,
        llm_timeout=app_settings.TIMEOUT_SEC,
    )


    try:
        yield
    finally:
        llm_client: LLMController | None = getattr(app.state, "llm_client", None)
        if llm_client is not None:
            await llm_client.groq_client.close()
        app.state.llm_client = None
        await app.state.db_engine.dispose()


app = FastAPI(
    title=app_settings.APP_NAME ,
    version=app_settings.APP_VERSION,
    lifespan=lifespan,
)

app.include_router(base)
app.include_router(inputs_router)


if __name__ == "__main__":
    uvicorn.run("main:app", port=5000, reload=True)