"""Эндпоинты корзины пользователя."""
from fastapi import APIRouter, Depends, HTTPException, status
import psycopg
from app.database import get_connection
from app.repositories import cart as cart_repo
from app.repositories import smartphones as smartphones_repo, laptops as laptops_repo
from app.routers.auth import get_current_user
from app.schemas.cart import CartItemAdd, CartItemUpdate, CartResponse

router = APIRouter(prefix="/cart", tags=["cart"])


def _check_product_and_stock(
        conn: psycopg.Connection,
        product_type: str,
        product_id: int,
        quantity: int
) -> None:
    product = (
        smartphones_repo.get_smartphone(conn, product_id)
        if product_type == "smartphone"
        else laptops_repo.get_laptop(conn, product_id)
    )
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Товар не найден")
    if product["stock"] < quantity:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Недостаточно единиц товара в наличии: доступно {product['stock']}",
        )


@router.get(
    "",
    response_model=CartResponse
)
def get_cart(
    current_user: dict = Depends(get_current_user),
    conn: psycopg.Connection = Depends(get_connection, scope="function")
) -> dict:
    return cart_repo.get_cart_with_items(conn, current_user["id"])


@router.post(
    "/items",
    response_model=CartResponse,
    status_code=status.HTTP_201_CREATED
)
def add_cart_item(
    payload: CartItemAdd,
    current_user: dict = Depends(get_current_user),
    conn: psycopg.Connection = Depends(get_connection, scope="function")
) -> dict:
    _check_product_and_stock(conn, payload.product_type, payload.product_id, payload.quantity)
    return cart_repo.add_item(
        conn,
        user_id=current_user["id"],
        product_type=payload.product_type,
        product_id=payload.product_id,
        quantity=payload.quantity,
    )


@router.patch(
    "/items/{item_id}",
    response_model=CartResponse
)
def update_cart_item(
    item_id: int,
    payload: CartItemUpdate,
    current_user: dict = Depends(get_current_user),
    conn: psycopg.Connection = Depends(get_connection, scope="function")
) -> dict:
    cart = cart_repo.update_item_quantity(conn, current_user["id"], item_id, payload.quantity)
    if cart is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Товар не найден")
    return cart


@router.delete(
    "/items/{item_id}",
    response_model=CartResponse
)
def delete_cart_item(
    item_id: int,
    current_user: dict = Depends(get_current_user),
    conn: psycopg.Connection = Depends(get_connection, scope="function")
) -> dict:
    cart = cart_repo.remove_item(conn, current_user["id"], item_id)
    if cart is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Товар не найден")
    return cart


@router.delete(
    "",
    response_model=CartResponse
)
def clear_user_cart(
    current_user: dict = Depends(get_current_user),
    conn: psycopg.Connection = Depends(get_connection, scope="function")
) -> dict:
    return cart_repo.clear_cart(conn, current_user["id"])