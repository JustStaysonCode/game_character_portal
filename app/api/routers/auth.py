from fastapi import APIRouter, Depends, HTTPException, status

from app.api.deps import get_current_user, get_login_uc, get_register_uc
from app.api.schemas import (
    TokenOut, UserLoginIn, UserOut, UserRegisterIn, user_to_out,
)
from app.application.use_cases.auth import LoginUser, RegisterUser
from app.domain.exceptions import AlreadyExists, InvalidCredentials

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("/register", response_model=TokenOut, status_code=201)
def register(data: UserRegisterIn, uc: RegisterUser = Depends(get_register_uc)):
    try:
        user, token = uc.execute(data.username, str(data.email), data.password)
    except AlreadyExists as e:
        raise HTTPException(400, f"{e.field} уже занят")
    except ValueError as e:
        raise HTTPException(400, str(e))
    return TokenOut(access_token=token, user=user_to_out(user))


@router.post("/login", response_model=TokenOut)
def login(data: UserLoginIn, uc: LoginUser = Depends(get_login_uc)):
    try:
        user, token = uc.execute(str(data.email), data.password)
    except InvalidCredentials:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Неверный email или пароль")
    except ValueError as e:
        raise HTTPException(400, str(e))
    return TokenOut(access_token=token, user=user_to_out(user))


@router.get("/me", response_model=UserOut)
def me(current=Depends(get_current_user)):
    return user_to_out(current)