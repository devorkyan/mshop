"""Проверка прав и текущего пользователя."""
from fastapi import Depends, Header, HTTPException, status
import psycopg
from app.database import get_connection
from app.repositories import users as users_repo


def get_current_user(
    x_user_id: int | None = Header(default=None, alias="X-User-Id"),
    conn: psycopg.Connection = Depends(get_connection, scope="function"),
) -> dict:
    if x_user_id is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="В запросе отсутствует заголовок X-User-Id")
    user = users_repo.get_by_id(conn, x_user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Пользователь не найден")
    return user


def require_admin(
        current_user: dict = Depends(get_current_user)
) -> dict:
    if current_user["role"] != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Нет прав доступа к данному действию",)
    return current_user