from fastapi import APIRouter,Depends
from app.schema.category_services_schema import addCategory,addService,addNewSlot
from app.models.serviceCategory_model import ServiceCategoryModel
from app.database.connection import get_db
from sqlalchemy.orm import Session
from app.services.admin_service import addNewCategory,addNewService,addNewTimeSlot


router=APIRouter(prefix="/admin",tags=["Admin"])

@router.post('/add-category')
def add_new_Category(category:addCategory,db:Session=Depends(get_db)):
    return addNewCategory(category,db)


@router.post('/add-service')
def add_new_Service(service:addService,db:Session=Depends(get_db)):
    return addNewService(service,db)

@router.post("/add-time-slot")
def add_new_time_slot(data:addNewSlot,db=Depends(get_db)):
    return addNewTimeSlot(data,db)
    


