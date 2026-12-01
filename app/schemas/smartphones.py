"""Схемы смартфонов."""
from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, Field


class SmartphoneCreate(BaseModel):
    brand: str = Field(min_length=1, max_length=50)
    model: str = Field(min_length=1, max_length=100)
    price: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    stock: int = Field(default=0, ge=0)
    os: str = Field(min_length=1, max_length=30)
    ram_gb: int = Field(gt=0, le=512)
    storage_gb: int = Field(gt=0)
    screen_inches: Decimal = Field(gt=0, max_digits=3, decimal_places=1)
    color: str | None = Field(default=None, max_length=30)


class SmartphoneUpdate(BaseModel):
    brand: str | None = Field(default=None, min_length=1, max_length=50)
    model: str | None = Field(default=None, min_length=1, max_length=100)
    price: Decimal | None = Field(default=None, gt=0, max_digits=10, decimal_places=2)
    stock: int | None = Field(default=None, ge=0)
    os: str | None = Field(default=None, min_length=1, max_length=30)
    ram_gb: int | None = Field(default=None, gt=0, le=512)
    storage_gb: int | None = Field(default=None, gt=0)
    screen_inches: Decimal | None = Field(default=None, gt=0, max_digits=3, decimal_places=1)
    color: str | None = Field(default=None, max_length=30)


class SmartphoneResponse(BaseModel):
    id: int
    brand: str
    model: str
    price: Decimal
    stock: int
    os: str
    ram_gb: int
    storage_gb: int
    screen_inches: Decimal
    color: str | None
    created_at: datetime