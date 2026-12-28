from fastapi import APIRouter,Depends
from app.database.connection import get_db
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.services_model import Services_Model


router=APIRouter(prefix="/services",tags=["Services"])

@router.get('/')
def get_services(category_id:int,db:Session=Depends(get_db)):
    query=select(Services_Model).where(Services_Model.category_id==category_id)
    services=db.execute(query).scalars().all()
    return{
        "data":services,
        "message":"Services Fetched Successfully!",
        "status":"success"
    }


