from contextlib import asynccontextmanager

from fastapi import FastAPI
import uvicorn

from controllers.LLMController import LLMController
from helper.config import get_settings
from routers.base import base
from routers.inputs import input as inputs_router
import requests
import os


app_settings = get_settings()

@asynccontextmanager
async def lifespan(app: FastAPI):
    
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


app = FastAPI(
    title=app_settings.APP_NAME ,
    version=app_settings.APP_VERSION,
    lifespan=lifespan,
)

app.include_router(base)
app.include_router(inputs_router)


if __name__ == "__main__":
    uvicorn.run("main:app", port=5000, reload=True)