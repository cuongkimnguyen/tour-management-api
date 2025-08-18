from pydantic import BaseSettings

class Settings(BaseSettings):
    JWT_SECRET: str
    JWT_ALG: str
    DATABASE_URL: str
    # Add other configuration variables as needed

    class Config:
        env_file = ".env.example"

settings = Settings()