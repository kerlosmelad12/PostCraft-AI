from fastapi import APIRouter,Depends
from helper import get_settings

base=APIRouter(
    prefix="/PostCraft",
     tags=['api_v1','base']
  
)

@base.get('/')
async def welcome(app_settings=Depends(get_settings)):
    app_name= app_settings.APP_NAME
    version=app_settings.APP_VERSION
        
    return {"app_name": app_name,
                "app_version":version}
