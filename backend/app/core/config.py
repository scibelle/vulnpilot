from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "VulnPilot"
    database_url: str = "postgresql+psycopg://vulnpilot:vulnpilot@db:5432/vulnpilot"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
