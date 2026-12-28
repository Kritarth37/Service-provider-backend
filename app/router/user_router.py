from fastapi import APIRouter,Depends
from app.schema.user_schema import RegisterUser,RegisterResponse,loginUser
from app.database.connection import get_db
from sqlalchemy.orm import Session
from app.services.user_service import registerUser,UserLogin,UserProfile,get_nearby_providers
from app.auth.auth import get_current_user

router=APIRouter(prefix='/user',tags=["user"])

@router.post('/register',response_model=RegisterResponse)
def register_user(user:RegisterUser,db:Session=Depends(get_db)):
    return registerUser(user,db)

@router.post('/login',response_model=RegisterResponse)
def loginUser(user:loginUser,db:Session=Depends(get_db)):
    return UserLogin(user,db)

@router.get('/profile',response_model=RegisterResponse)
def profileUser(user=Depends(get_current_user)):
    return UserProfile(user)

@router.get('/nearby-providers')
def get_NearyBy_providers(latitude:float,longitude:float,db=Depends(get_db)):
    return get_nearby_providers(latitude,longitude,db)


