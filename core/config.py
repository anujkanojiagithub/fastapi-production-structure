from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str = "db hard coded"
    PROJECT_NAME: str = "pn hardcoded"


settings = Settings()
