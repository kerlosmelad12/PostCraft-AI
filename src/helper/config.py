from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_VERSION: str = "0.0.1"
    APP_NAME: str = "PostCraft-AI"

    # --- Text Input ---
    INPUT_TEXT_MAX_CHARS: int = 5000
    INPUT_TEXT_MIN_CHARS: int = 20

    # --- Voice Input ---
    AUDIO_MAX_SIZE_MB: int = 25
    AUDIO_ALLOWED_EXTENSIONS: str = "mp3,m4a,wav,webm,ogg"
    AUDIO_UPLOAD_DIR: str = "./assets/audio"

    # --- Link Input ---
    LINK_FETCH_TIMEOUT_SEC: int = 10
    LINK_BLOCK_PRIVATE_IPS: bool = True
    LINK_SUMMARY_MAX_CHARS: int = 3500
    LINK_SUMMARY_MIN_CHARS: int = 20
    LINK_UPLOAD_DIR: str = "./assets/links"


    # --- Groq & STT (Voice) ---
    GROQ_API_KEY: str
    STT_PROVIDER: str
    STT_MODEL: str
    STT_LANGUAGE: str= None
    TIMEOUT_SEC: int

    # --- Link Summarizer LLM ---
    SUMMARY_PROVIDER: str
    SUMMARY_MODEL: str
    SUMMARY_TEMPERATURE: float
    MODEL_MAX_CHARS:int



    # --- Postgres Database ---
    POSTGRES_USER:str
    POSTGRES_PASSWORD:str
    POSTGRES_DB:str
    POSTGRES_PORT:int
    POSTGRES_HOST:str





    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def audio_extensions(self) -> list[str]:

       return[ '.'+ val for val in self.AUDIO_ALLOWED_EXTENSIONS.split(',')]
      


def get_settings() -> Settings:
    return Settings()