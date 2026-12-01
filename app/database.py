"""Подключение к базе данных PostgreSQL"""
import psycopg
from psycopg.rows import dict_row
from app.config import settings

def get_connection():
    """Открывает соединение с БД на время одного HTTP-запроса"""
    conn = psycopg.connect(settings.database_url, row_factory=dict_row)
    try:
        yield conn
    finally:
        conn.close()