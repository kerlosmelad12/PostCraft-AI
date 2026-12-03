from fastapi import APIRouter,Depends
from helper import get_settings

input=APIRouter(
    prefix="/PostCraft",
     tags=['api_v1','input']
  
)
@input.post("/input")
async def upload_text():
    pass