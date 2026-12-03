from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List
class Settings(BaseSettings):
    APP_VERSION="0.0.1"
    APP_NAME="PostCraft-AI"
   


    model_config = SettingsConfigDict(env_file=".env")

def get_settings():
    return Settings()