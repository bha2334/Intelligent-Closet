from pydantic import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Cloth Analyzer"
    MAX_IMAGE_SIZE_MB: int = 5

settings = Settings()