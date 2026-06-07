from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
  
  APP_NAME: str = "AstraRisk Financial API"
  APP_ENV: str = "development"
  
  POSTGRES_HOST: str
  POSTGRES_PORT: int
  POSTGRES_DB: str
  POSTGRES_USER: str
  POSTGRES_PASSWORD: str
  
  JWT_SECRET_KEY: str
  JWT_ALGORITHM: str = "HS256"
  JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
  
  model_config = SettingsConfigDict(
      env_file=".env",
      extra="ignore",
    )
  
  
settings = Settings()