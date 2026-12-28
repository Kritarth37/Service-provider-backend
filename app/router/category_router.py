from fastapi import APIRouter,Depends
from app.database.connection import get_db
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.serviceCategory_model import ServiceCategoryModel

router=APIRouter(prefix="/category",tags=["Category"])

@router.get('')
def get_Category(db:Session=Depends(get_db)):
    query=select(ServiceCategoryModel)
    category=db.execute(query).scalars().all()

    return{
        "data":category,
        "message":"Categories Fetched Successfully!",
        "status":"success"
    }
    
