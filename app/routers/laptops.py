"""Эндпоинты для работы с ноутбуками."""
from decimal import Decimal
from fastapi import APIRouter, Depends, HTTPException, Query, status

import psycopg
from psycopg.errors import ForeignKeyViolation
from app.database import get_connection

from app.repositories import laptops as laptops_repo
from app.routers.auth import require_admin
from app.schemas.laptops import (
    LaptopCreate,
    LaptopResponse,
    LaptopUpdate
)

router = APIRouter(prefix="/laptops", tags=["laptops"])


@router.get("/laptops", response_model=list[LaptopResponse])
def get_laptops(
    brand: str | None = Query(default=None),
    min_ram: int | None = Query(default=None, gt=0),
    min_price: Decimal | None = Query(default=None, gt=0),
    max_price: Decimal | None = Query(default=None, gt=0),
    conn: psycopg.Connection = Depends(get_connection)
) -> list[dict]:
    return laptops_repo.list_laptops(conn, brand=brand, min_ram=min_ram, min_price=min_price, max_price=max_price)


@router.get("/laptops/{item_id}", response_model=LaptopResponse)
def get_laptop(
    item_id: int,
    conn: psycopg.Connection = Depends(get_connection)
) -> dict:
    item = laptops_repo.get_laptop(conn, item_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ноутбук не найден")
    return item


@router.post(
    "/laptops",
    response_model=LaptopResponse,
    status_code=status.HTTP_201_CREATED
)
def create_laptop(
    payload: LaptopCreate,
    conn: psycopg.Connection = Depends(get_connection)
) -> dict:
    return laptops_repo.create_laptop(conn, payload.model_dump())


@router.patch(
    "/laptops/{item_id}",
    response_model=LaptopResponse
)
def update_laptop(
    item_id: int,
    payload: LaptopUpdate,
    conn: psycopg.Connection = Depends(get_connection)
) -> dict:
    updated = laptops_repo.update_laptop(conn, item_id, payload.model_dump(exclude_unset=True))
    if not updated:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ноутбук не найден")
    return updated


@router.delete(
    "/laptops/{item_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(require_admin)]
)
def delete_laptop(
    item_id: int,
    conn: psycopg.Connection = Depends(get_connection)
) -> None:
    try:
        deleted = laptops_repo.delete_laptop(conn, item_id)
    except ForeignKeyViolation as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Нельзя удалить ноутбук, находящийся в чьей-то корзине",
        ) from exc
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ноутбук не найден")