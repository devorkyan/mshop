"""Репозиторий каталога смартфонов и ноутбуков."""
from decimal import Decimal
import psycopg


def list_laptops(
    conn: psycopg.Connection,
    brand: str | None = None,
    min_ram: int | None = None,
    min_price: Decimal | None = None,
    max_price: Decimal | None = None,
) -> list[dict]:
    query = """
        SELECT id, brand, model, price, stock, cpu, gpu, ram_gb, storage_gb, screen_inches, created_at
        FROM laptops
        WHERE 1=1
    """
    params: list = []
    if brand:
        query += " AND LOWER(brand) = LOWER(%s)"
        params.append(brand)
    if min_ram is not None:
        query += " AND ram_gb >= %s"
        params.append(min_ram)
    if min_price is not None:
        query += " AND price >= %s"
        params.append(min_price)
    if max_price is not None:
        query += " AND price <= %s"
        params.append(max_price)
    query += " ORDER BY id"
    return [dict(r) for r in conn.execute(query, params).fetchall()]


def get_laptop(conn: psycopg.Connection, laptop_id: int) -> dict | None:
    row = conn.execute(
        """
        SELECT id, brand, model, price, stock, cpu, gpu, ram_gb, storage_gb, screen_inches, created_at
        FROM laptops WHERE id = %s
        """,
        (laptop_id,),
    ).fetchone()
    return dict(row) if row else None


def create_laptop(conn: psycopg.Connection, data: dict) -> dict:
    row = conn.execute(
        """
        INSERT INTO laptops (brand, model, price, stock, cpu, gpu, ram_gb, storage_gb, screen_inches)
        VALUES (%(brand)s, %(model)s, %(price)s, %(stock)s, %(cpu)s, %(gpu)s, %(ram_gb)s, %(storage_gb)s, %(screen_inches)s)
        RETURNING id, brand, model, price, stock, cpu, gpu, ram_gb, storage_gb, screen_inches, created_at
        """,
        data,
    ).fetchone()
    return dict(row)


def update_laptop(conn: psycopg.Connection, item_id: int, fields: dict) -> dict | None:
    if not fields:
        return get_laptop(conn, item_id)
    assignments = ", ".join(f"{k} = %s" for k in fields)
    values = list(fields.values()) + [item_id]
    row = conn.execute(
        f"""
        UPDATE laptops
        SET {assignments}
        WHERE id = %s
        RETURNING id, brand, model, price, stock, cpu, gpu, ram_gb, storage_gb, screen_inches, created_at
        """,
        values,
    ).fetchone()
    return dict(row) if row else None


def delete_laptop(conn: psycopg.Connection, item_id: int) -> bool:
    cur = conn.execute("DELETE FROM laptops WHERE id = %s", (item_id,))
    return cur.rowcount > 0