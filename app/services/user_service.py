from app.schema.user_schema import RegisterUser,loginUser
from app.models.user_model import UserModel
from app.core.security import create_hashed_password,verify_hash_password
from app.auth.jwt_handler import create_access_token
from fastapi import HTTPException,status
from sqlalchemy.orm import Session,selectinload
from sqlalchemy import select, func, Float
from app.models.providerLocation_model import ProviderLocationModel
from app.models.serviceProvider_model import ServiceProviderModel

def registerUser(user:RegisterUser,db):
    existing_user=db.query(UserModel).filter(
        UserModel.email==user.email
    ).first()

    if existing_user is not None:
        raise HTTPException(status_code=400,detail="Email Already Exists!")
    hash_password=create_hashed_password(user.password)
    new_user=UserModel(
        email=user.email,
        password=hash_password,
        name=user.name.strip(),
        phone=user.phone,
        country_code=user.country_code,
        role=user.role
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    token=create_access_token(new_user.id,new_user.role)
    new_user.token=token

    return {
        "data":new_user,
        "status":"success",
        "message":"User Register Successfully!"
    }

def UserLogin(user:loginUser,db):
    existing_user=db.query(UserModel).filter(
        UserModel.email==user.email
    ).first()
    if existing_user is None:
        raise HTTPException(
            status_code=404,
            detail="User Not found!"
        )
    verify=verify_hash_password(user.password,existing_user.password)
    if not verify:
        raise HTTPException(
            status_code=400,
            detail="Invalid User Details!"
        )
    token=create_access_token(existing_user.id,existing_user.role)
    existing_user.token=token
    return {
        "data":existing_user,
        "status":"success",
        "message":"User Login Successfully!"
    }

def UserProfile(user):
    return {
        "data":user,
        "message":"Profile fetched Successfully!",
        "status":"success"
    }

def get_nearby_providers(
    latitude: float,
    longitude: float,
    db: Session
):

    distance = 6371 * 2 * func.asin(
        func.sqrt(
            func.pow(
                func.sin(
                    func.radians(ProviderLocationModel.latitude - latitude) / 2
                ), 2
            ) +
            func.cos(func.radians(latitude)) *
            func.cos(func.radians(ProviderLocationModel.latitude)) *
            func.pow(
                func.sin(
                    func.radians(ProviderLocationModel.longitude - longitude) / 2
                ), 2
            )
        )
    )
    query = (
    select(
        ProviderLocationModel,
        ServiceProviderModel,
        UserModel
    )
    .join(
        ServiceProviderModel,
        ProviderLocationModel.provider_id == ServiceProviderModel.provider_id
    )
    .join(
        UserModel,
        ServiceProviderModel.user_id == UserModel.id
    )
    .where(distance <= 5)
)

    result = db.execute(query).all()
    response = []

    for location, provider, user in result:
        response.append({
            "provider_id": provider.provider_id,
            "user_id": user.id,
            "name": user.name,
            "email": user.email,
            "latitude": location.latitude,
            "longitude": location.longitude
        })

    return response