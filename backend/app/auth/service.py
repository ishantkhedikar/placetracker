from fastapi import HTTPException
from app.auth.utils import get_user_by_email, create_user
from app.core.security import hash_password, verify_password, create_access_token

def register_user(user_data):
    existing_user = get_user_by_email(user_data.email)

    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")

    user = {
        "name": user_data.name,
        "email": user_data.email,
        "password": hash_password(user_data.password),
        "role": user_data.role
    }

    create_user(user)

    return {"message": "User registered successfully"}

def login_user(user_data):
    user = get_user_by_email(user_data.email)

    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    if not verify_password(user_data.password, user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({
        "email": user["email"],
        "role": user["role"]
    })

    return {
        "access_token": token,
        "token_type": "bearer"
    }