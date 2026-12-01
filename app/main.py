"""Точка входа приложения Mshop"""
import psycopg
from fastapi import Depends, FastAPI
from app.database import get_connection


app = FastAPI(
    title="MShop API",
    description="Магазин смартфонов и ноутбуков.",
    version="0.0.1",
)


@app.get("/health", tags=["health"])
def health() -> dict:
    """Проверяет, что приложение запущено и отвечает на запросы.
    Returns:
        dict: ``{"status": "ok"}``.
    """
    return {"status": "ok"}


@app.get("/health/db", tags=["health"])
def health_db(conn: psycopg.Connection = Depends(get_connection)) -> dict:
    """Проверяет, что приложение может подключиться к PostgreSQL.
    Args:
        conn: Соединение с БД, выдаётся через ``get_connection``.
    Returns:
        dict: ``{"status": "ok", "database": "connected"}``.
    """
    conn.execute("SELECT 1")
    return {"status": "ok", "database": "connected"}