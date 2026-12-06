"""Эндпоинты регистрации и входа."""
from fastapi import APIRouter, Depends, HTTPException, status
import psycopg
from app.database import get_connection
from app.repositories import users as users_repo
from app.schemas.auth import TokenResponse, UserLogin, UserRegister, UserResponse

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def register(
        payload: UserRegister,
        conn: psycopg.Connection = Depends(get_connection, scope="function")
) -> dict:
    if users_repo.get_by_email(conn, payload.email):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User with this email already exists",
        )
    return users_repo.create_user(
        conn,
        email=payload.email,
        password=payload.password,
        full_name=payload.full_name,
        role="user",
    )


@router.post(
    "/login",
    response_model=TokenResponse
)
def login(
        payload: UserLogin,
        conn: psycopg.Connection = Depends(get_connection, scope="function")
) -> dict:
    user_row = users_repo.get_by_email(conn, payload.email)
    if not user_row or not users_repo.verify_password(payload.password, user_row["password_hash"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )
    user_public = {k: v for k, v in user_row.items() if k != "password_hash"}
    return {
        "access_token": f"mock-token-user-{user_row['id']}",
        "token_type": "bearer",
        "user": user_public,
    }