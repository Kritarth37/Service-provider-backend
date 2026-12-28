from fastapi import HTTPException
from app.schema.category_services_schema import addCategory,addService,addNewSlot
from app.models.serviceCategory_model import ServiceCategoryModel
from app.models.services_model import Services_Model
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.slot_model import SlotModel

def addNewCategory(category:addCategory,db:Session):
    # check role of admin for now skipping it now
    new_Category=ServiceCategoryModel(
        name=category.name
    )
    db.add(new_Category)
    db.commit()
    db.refresh(new_Category)

    return {
        "data":new_Category,
        "message":"Category Added Successfully!",
        "status":"success"
    }

def addNewService(service:addService,db:Session):
    # check role of admin for now skipping it now
    new_service=Services_Model(
        category_id=service.category_id,
        name=service.name
    )
    db.add(new_service)
    db.commit()
    db.refresh(new_service)

    return {
        "data":new_service,
        "message":"Service Added Successfully!",
        "status":"success"
    }


def addNewTimeSlot(data:addNewSlot,db:Session):
    stmt = select(SlotModel).where(
        data.start_time < SlotModel.end_time,
        data.end_time > SlotModel.start_time,
        SlotModel.is_active == True
    )

    existing_slot = db.execute(stmt).scalar_one_or_none()
    if existing_slot is not None:
        raise HTTPException(status_code=400,details="Slot time overlaps with existing slot")
    
    new_slot=SlotModel(
        start_time=data.start_time,
        end_time=data.end_time,
        base_price=data.base_price
    )
    db.add(new_slot)
    db.commit()
    db.refresh(new_slot)

    return{
        "data":new_slot,
        "message":"New Slot Added Successfully!",
        "status":"success"
    }
