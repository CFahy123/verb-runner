from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    API_V1_STR: str

    model_config = SettingsConfigDict(
        env_file=".envs/.env"
    )

settings = Settings()