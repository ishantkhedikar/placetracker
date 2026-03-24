from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from app.auth.schema import UserRegister, TokenResponse
from app.auth.service import register_user, login_user

router = APIRouter()

@router.post("/register")
def register(user: UserRegister):
    return register_user(user)

@router.post("/login", response_model=TokenResponse)
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    class LoginData:
        email = form_data.username
        password = form_data.password

    return login_user(LoginData)