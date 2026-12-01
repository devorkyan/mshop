"""Схемы корзины и позиций корзины."""
from datetime import datetime
from decimal import Decimal
from typing import Literal
from pydantic import BaseModel, Field, model_validator


class CartItemAdd(BaseModel):
    product_type: Literal["smartphone", "laptop"]
    product_id: int = Field(gt=0)
    quantity: int = Field(default=1, gt=0)


class CartItemUpdate(BaseModel):
    quantity: int = Field(gt=0)


class CartItemDetail(BaseModel):
    id: int
    product_type: Literal["smartphone", "laptop"]
    product_id: int
    brand: str
    model: str
    unit_price: Decimal
    quantity: int
    line_total: Decimal


class CartResponse(BaseModel):
    id: int
    user_id: int
    created_at: datetime
    items: list[CartItemDetail]
    total_items: int
    total_price: Decimal

    @model_validator(mode="after")
    def _ensure_non_negative(self) -> "CartResponse":
        return self