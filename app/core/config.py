from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://myuser:mypassword@localhost:5432/mydb"
    SECRET_KEY: str = "SECRETSECRETSECRETSECRETSECRETSECRETSECRETSECRET"
    POSTGRES_DB: str = "placeholder"
    POSTGRES_USER: str = "placeholder"
    POSTGRES_PASSWORD: str = "placeholder"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    class Config:
        env_file = ".env"


settings = Settings()
