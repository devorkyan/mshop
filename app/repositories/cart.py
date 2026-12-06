"""Репозиторий корзины пользователя."""
from decimal import Decimal
import psycopg


def get_or_create_cart(conn: psycopg.Connection, user_id: int) -> dict:
    row = conn.execute(
        "SELECT id, user_id, created_at FROM carts WHERE user_id = %s",
        (user_id,),
    ).fetchone()
    if row:
        return dict(row)
    created = conn.execute(
        """
        INSERT INTO carts (user_id)
        VALUES (%s)
        ON CONFLICT (user_id) DO UPDATE SET user_id = EXCLUDED.user_id
        RETURNING id, user_id, created_at
        """,
        (user_id,),
    ).fetchone()
    return dict(created)


def get_cart_with_items(conn: psycopg.Connection, user_id: int) -> dict:
    cart = get_or_create_cart(conn, user_id)
    rows = conn.execute(
        """
        SELECT
            ci.id,
            CASE WHEN ci.smartphone_id IS NOT NULL THEN 'smartphone' ELSE 'laptop' END AS product_type,
            COALESCE(ci.smartphone_id, ci.laptop_id) AS product_id,
            COALESCE(s.brand, l.brand) AS brand,
            COALESCE(s.model, l.model) AS model,
            COALESCE(s.price, l.price) AS unit_price,
            ci.quantity
        FROM cart_items ci
        LEFT JOIN smartphones s ON s.id = ci.smartphone_id
        LEFT JOIN laptops l ON l.id = ci.laptop_id
        WHERE ci.cart_id = %s
        ORDER BY ci.id
        """,
        (cart["id"],),
    ).fetchall()

    items: list[dict] = []
    total_items = 0
    total_price = Decimal("0.00")
    for r in rows:
        unit_price = Decimal(str(r["unit_price"]))
        qty = int(r["quantity"])
        line_total = unit_price * qty
        items.append(
            {
                "id": r["id"],
                "product_type": r["product_type"],
                "product_id": r["product_id"],
                "brand": r["brand"],
                "model": r["model"],
                "unit_price": unit_price,
                "quantity": qty,
                "line_total": line_total,
            }
        )
        total_items += qty
        total_price += line_total

    return {
        "id": cart["id"],
        "user_id": cart["user_id"],
        "created_at": cart["created_at"],
        "items": items,
        "total_items": total_items,
        "total_price": total_price,
    }


def add_item(
    conn: psycopg.Connection,
    user_id: int,
    product_type: str,
    product_id: int,
    quantity: int,
) -> dict:
    cart = get_or_create_cart(conn, user_id)
    if product_type == "smartphone":
        conn.execute(
            """
            INSERT INTO cart_items (cart_id, smartphone_id, laptop_id, quantity)
            VALUES (%s, %s, NULL, %s)
            ON CONFLICT (cart_id, smartphone_id) WHERE smartphone_id IS NOT NULL
            DO UPDATE SET quantity = cart_items.quantity + EXCLUDED.quantity
            """,
            (cart["id"], product_id, quantity),
        )
    else:
        conn.execute(
            """
            INSERT INTO cart_items (cart_id, smartphone_id, laptop_id, quantity)
            VALUES (%s, NULL, %s, %s)
            ON CONFLICT (cart_id, laptop_id) WHERE laptop_id IS NOT NULL
            DO UPDATE SET quantity = cart_items.quantity + EXCLUDED.quantity
            """,
            (cart["id"], product_id, quantity),
        )
    return get_cart_with_items(conn, user_id)


def update_item_quantity(
    conn: psycopg.Connection,
    user_id: int,
    product_id: int,
    quantity: int,
) -> dict | None:
    cart = get_or_create_cart(conn, user_id)
    row = conn.execute(
        """
        UPDATE cart_items
        SET quantity = %s
        WHERE id = %s AND cart_id = %s
        RETURNING id
        """,
        (quantity, product_id, cart["id"]),
    ).fetchone()
    if not row:
        return None
    return get_cart_with_items(conn, user_id)


def remove_item(conn: psycopg.Connection, user_id: int, product_id: int) -> dict | None:
    cart = get_or_create_cart(conn, user_id)
    cur = conn.execute(
        "DELETE FROM cart_items WHERE id = %s AND cart_id = %s",
        (product_id, cart["id"]),
    )
    if cur.rowcount == 0:
    if cur.rowcount == 0:
        return None
    return get_cart_with_items(conn, user_id)


def clear_cart(conn: psycopg.Connection, user_id: int) -> dict:
    cart = get_or_create_cart(conn, user_id)
    conn.execute("DELETE FROM cart_items WHERE cart_id = %s", (cart["id"],))
    return get_cart_with_items(conn, user_id)