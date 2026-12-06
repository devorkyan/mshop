"""Точка входа приложения Mshop"""
from pathlib import Path
import psycopg
from fastapi import Depends, FastAPI
from app.database import get_connection
from app.routers import users, cart, smartphones, laptops

app = FastAPI(
    title="MShop API",
    description="Магазин смартфонов и ноутбуков.",
    version="0.1.0",
)

app.include_router(users.router)
app.include_router(smartphones.router)
app.include_router(laptops.router)
app.include_router(cart.router)


@app.get("/health", tags=["health"])
def health() -> dict:
    """Проверяет, что приложение запущено и отвечает на запросы."""
    return {"status": "ok"}


@app.get("/health/db", tags=["health"])
def health_db(conn: psycopg.Connection = Depends(get_connection, scope="function")) -> dict:
    """Проверяет, что приложение может подключиться к PostgreSQL."""
    conn.execute("SELECT 1")
    return {"status": "ok", "database": "connected"}