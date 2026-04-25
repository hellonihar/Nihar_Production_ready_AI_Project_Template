from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", 
        env_file_encoding="utf-8",
        extra="ignore"
    )

    APP_NAME: str = "AI Project Template"
    DEBUG: bool = False
    LOG_LEVEL: str = "INFO"
    
    OPENAI_API_KEY: str | None = None
    ANTHROPIC_API_KEY: str | None = None

settings = Settings()
