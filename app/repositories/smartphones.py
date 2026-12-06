"""Репозиторий смартфонов."""
from decimal import Decimal
import psycopg


def list_smartphones(
        conn: psycopg.Connection,
        brand: str | None = None,
        os_name: str | None = None,
        max_price: Decimal | None = None,
        min_price: Decimal | None = None
) -> list[dict]:
    query = """
    SELECT id, brand, model, price, stock, os, ram_gb, storage_gb, screen_inches, color, created_at
    FROM smartphones
    WHERE 1=1
    """
    params: list[dict] = []
    if brand:
        query += " AND LOWER(brand) = LOWER(%s)"
        params.append(brand)
    if os_name:
        query += " AND LOWER(os) = LOWER(%s)"
        params.append(os_name)
    if max_price is not None:
        query += " AND price <= %s"
        params.append(max_price)
    if min_price is not None:
        query += " AND price >= %s"
        params.append(min_price)
    query += " ORDER BY id"
    return [dict(r) for r in conn.execute(query, params).fetchall()]

def get_smartphone(conn: psycopg.Connection, smartphone_id: int) -> dict | None:
    row = conn.execute(
        """
        SELECT id, brand, model, price, stock, os, ram_gb, storage_gb, screen_inches, color, created_at
        FROM smartphones WHERE id = %s
        """,
        (smartphone_id,)
    ).fetchone()
    return dict(row) if row else None

def create_smartphone(conn: psycopg.Connection, data: dict) -> dict:
    row = conn.execute(
        """
        INSERT INTO smartphones (brand, model, price, stock, os, ram_gb, storage_gb, screen_inches, color)
        VALUES (%(brand)s, %(model)s, %(price)s, %(stock)s, %(os)s, %(ram_gb)s, %(storage_gb)s, %(screen_inches)s, %(color)s)
        RETURNING id, brand, model, price, stock, os, ram_gb, storage_gb, screen_inches, color, created_at
        """,
        data,
    ).fetchone()
    return dict(row)

def update_smartphone(conn: psycopg.Connection, smartphone_id: int, fields: dict) -> dict | None:
    if not fields:
        return get_smartphone(conn, smartphone_id)
    assignments = ", ".join(f"{k} = %s" for k in fields)
    values = list(fields.values()) + [smartphone_id]
    row = conn.execute(
        f"""
        UPDATE smartphones
        SET {assignments}
        WHERE id = %s
        RETURNING id, brand, model, price, stock, os, ram_gb, storage_gb, screen_inches, color, created_at
        """,
        values,
    ).fetchone()
    return dict(row) if row else None

def delete_smartphone(conn: psycopg.Connection, item_id: int) -> bool:
    cur = conn.execute("DELETE FROM smartphones WHERE id = %s", (item_id,))
    return cur.rowcount > 0