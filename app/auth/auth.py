from app.database.connection import SessionLocal
from app.models.user_model import UserModel
from fastapi import Depends, HTTPException,status
from fastapi.security import HTTPAuthorizationCredentials,HTTPBearer
from app.auth.jwt_handler import decode_access_token
from sqlalchemy.orm import Session
import jwt
from app.database.connection import get_db

SECRET_KEY = "RXXCN2FWJ7cTjV5xk2NQhaxoCSH9VE2DnxT9xX7f_1Y"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 300

bearer_scheme = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
    db: Session = Depends(get_db)
):
    token = credentials.credentials

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        user_id = payload.get("sub")

        if not user_id:
            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )

    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    user = db.query(UserModel).filter(
        UserModel.id == int(user_id)
    ).first()

    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    if not user.is_active:
        raise HTTPException(status_code=403, detail="Account inactive")

    return user