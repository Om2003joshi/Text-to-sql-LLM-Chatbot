from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Database
    DB_HOST: str
    DB_PORT: int
    DB_NAME: str
    DB_USER: str
    DB_PASSWORD: str

    # LLM
    LLM_PROVIDER: str

    # Gemini
    GEMINI_API_KEY: str
    GEMINI_MODEL: str

    # Ollama
    OLLAMA_MODEL: str
    OLLAMA_BASE_URL: str

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()