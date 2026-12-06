"""Эндпоинты для работы со смартфонами."""
from decimal import Decimal
from fastapi import APIRouter, Depends, HTTPException, Query, status

import psycopg
from psycopg.errors import ForeignKeyViolation
from app.database import get_connection

from app.repositories import smartphones as smartphones_repo
from app.routers.auth import require_admin
from app.schemas.smartphones import (
    SmartphoneCreate,
    SmartphoneUpdate,
    SmartphoneResponse
)

router = APIRouter(prefix="/smartphones", tags=["smartphones"])


@router.get(
    "",
    response_model=list[SmartphoneResponse]
)
def list_smartphones(
        brand: str | None = Query(default=None),
        os: str | None = Query(default=None),
        min_price: Decimal | None = Query(default=None),
        max_price: Decimal | None = Query(default=None),
        conn: psycopg.Connection = Depends(get_connection, scope="function")
) -> list[dict]:
    return smartphones_repo.list_smartphones(conn, brand=brand, os_name=os, min_price=min_price, max_price=max_price)


@router.get(
    "/{smartphone_id}"
)
def get_smartphone(
        smartphone_id: int,
        conn: psycopg.Connection = Depends(get_connection, scope="function")
) -> dict:
    smartphone = smartphones_repo.get_smartphone(conn, smartphone_id)
    if not smartphone:
        raise HTTPException(status_code=404, detail="Смартфон не найден")
    return smartphone

@router.post(
    "",
    response_model=SmartphoneResponse
)
def create_smartphone(
        payload: SmartphoneCreate,
        conn: psycopg.Connection = Depends(get_connection, scope="function")
) -> dict:
    return smartphones_repo.create_smartphone(conn, payload.model_dump())

@router.patch(
    "/{smartphone_id}",
    response_model=SmartphoneResponse
)
def update_smartphone(
        smartphone_id: int,
        payload: SmartphoneUpdate,
        conn: psycopg.Connection = Depends(get_connection, scope="function")
) -> dict:
    smartphone = smartphones_repo.update_smartphone(conn, smartphone_id, payload.model_dump(exclude_unset=True))
    if not smartphone:
        raise HTTPException(status_code=404, detail="Смартфон не найден")
    return smartphone

@router.delete(
    "/{smartphone_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(require_admin)]
)
def delete_smartphone(
        smartphone_id: int,
        conn: psycopg.Connection = Depends(get_connection, scope="function")
) -> None:
    try:
        deleted_item = smartphones_repo.delete_smartphone(conn, smartphone_id)
    except ForeignKeyViolation as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail="Нельзя удалить смартфон, находящийся в чьей-то корзине"
        ) from exc
    if not deleted_item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Смартфон не найден")