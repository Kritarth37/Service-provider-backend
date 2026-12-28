import jwt
from datetime import datetime, timedelta, timezone
from fastapi import HTTPException

SECRET_KEY = "RXXCN2FWJ7cTjV5xk2NQhaxoCSH9VE2DnxT9xX7f_1Y"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 300

def create_access_token(user_id:int,role:str):
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload={
        "sub":str(user_id),
        "role":str(role),
        "exp":expire
    }
    token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token

def decode_access_token(token:str):
    try:
        result= jwt.decode(
            token,
            SECRET_KEY,
            algorithms=ALGORITHM,
        )
        user_id=result.get('sub')
        if user_id is None:
            return None
        
    except jwt.ExpiredSignatureError:
        raise HTTPException(
        status_code=401,
        detail="Token has expired. Please login again."
    )
    
    return user_id

