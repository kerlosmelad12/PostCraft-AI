from contextlib import asynccontextmanager

from fastapi import FastAPI

from .routers.base import base


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup logic goes here (before the yield)
    yield
    # Shutdown logic goes here (after the yield)


app = FastAPI(lifespan=lifespan)



app.include_router(base)
app.include_router()