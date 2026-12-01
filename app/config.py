"""Настройки приложения Mshop"""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Параметры приложения, читаемые из окружения и файла ``.env``"""

    database_url: str
    model_config = SettingsConfigDict(env_file=".env", extra="ignore") # игнор лишних переменных в .env

settings = Settings()