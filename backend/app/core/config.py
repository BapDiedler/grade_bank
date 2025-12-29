from pydantic import BaseSettings

class Settings(BaseSettings):
    SECRET_KEY: str = "CHANGE_ME"
    DB_USER="b_grade"
    DB_PASSWORD="Gedape+8"
    DB_HOST="localhost"
    DB_PORT=5432
    DB_NAME="bancaire"
    JWT_ALGO: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15

settings = Settings()
