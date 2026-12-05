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


@router.get("/smartphones", response_model=list[SmartphoneResponse])
def list_smartphones(
        brand: str | None = Query(default=None),
        os: str | None = Query(default=None),
        max_price: Decimal | None = Query(default=None),
        min_price: Decimal | None = Query(default=None),
        conn: psycopg.Connection = Depends(get_connection)
) -> list[dict]:
    return smartphones_repo.list_smartphones(conn, brand=brand, os_name=os, max_price=max_price, min_price=min_price)


@router.get("/smartphones/{smartphone_id}")
def get_smartphone(
        item_id: int,
        conn: psycopg.Connection = Depends(get_connection)
) -> dict:
    item = smartphones_repo.get_smartphone(conn, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Смартфон не найден")
    return item

@router.post("/smartphones", response_model=SmartphoneResponse)
def create_smartphone(
        payload: SmartphoneCreate,
        conn: psycopg.Connection = Depends(get_connection)
) -> dict:
    return smartphones_repo.create_smartphone(conn, payload.model_dump())

@router.patch(
    "/smartphones/{smartphone_id}",
    response_model=SmartphoneResponse
)
def update_smartphone(
        item_id: int,
        payload: SmartphoneUpdate,
        conn: psycopg.Connection = Depends(get_connection)
) -> dict:
    item = smartphones_repo.update_smartphone(conn, item_id, payload.model_dump(exclude_unset=True))
    if not item:
        raise HTTPException(status_code=404, detail="Смартфон не найден")
    return item

@router.delete(
    "/smartphones/{smartphone_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(require_admin)]
)
def delete_smartphone(
        item_id: int,
        conn: psycopg.Connection = Depends(get_connection)
) -> None:
    try:
        deleted_item = smartphones_repo.delete_smartphone(conn, item_id)
    except ForeignKeyViolation as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail="Нельзя удалить смартфон, находящийся в чьей-то корзине"
        ) from exc
    if not deleted_item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Смартфон не найден")