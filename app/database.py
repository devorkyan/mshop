"""Подключение к базе данных PostgreSQL"""
from collections.abc import Generator
import psycopg
from psycopg.rows import dict_row
from app.config import settings


def get_connection() -> Generator[psycopg.Connection, None, None]:
    """Открывает соединение с БД на время одного HTTP-запроса."""
    conn = psycopg.connect(settings.database_url, row_factory=dict_row)
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()