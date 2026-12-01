"""Репозиторий пользователей."""
import hashlib
import hmac
import os

import psycopg

def hash_password(password: str) -> str:
    salt = os.urandom(16).hex()
    dk = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 100_000).hex()
    return f"{salt}${dk}"

def verify_password(password: str, stored_hash: str) -> bool:
    try:
        salt, dk = stored_hash.split("$", 1)
    except ValueError:
        return False
    computed = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 100_000).hex()
    return hmac.compare_digest(computed, dk)

def get_by_email(conn: psycopg.Connection, email: str) -> dict | None:
    row = conn.execute(
        """
        SELECT id, email, password_hash, full_name, role, created_at
        FROM users
        WHERE LOWER(email) = LOWER(%s)""", (email,)).fetchone()
    return dict(row) if row else None

def get_by_id(conn: psycopg.Connection, id: int) -> dict | None:
    row = conn.execute(
        """SELECT id, email, password_hash, full_name, role, created_at
        FROM users
        WHERE id = %s""",(id,)).fetchone()
    return dict(row) if row else None

def create_user(conn: psycopg.Connection, email: str, password: str, full_name: str, role: str = "user") -> dict:
    pw_hash = hash_password(password)
    row = conn.execute(
        """
        INSERT INTO users (email, password_hash, full_name, role)
        VALUES (%s, %s, %s, %s)
        RETURNING id, email, full_name, role, created_at
        """,(email.strip().lower(), pw_hash, full_name.strip(), role)).fetchone()
    return dict(row)