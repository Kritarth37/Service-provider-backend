from app.schema.provider_schema import UpdateProviderProfile,addServices,LatLong,SlotsInput
from fastapi import HTTPException,status
from app.models.serviceProvider_model import ServiceProviderModel
from sqlalchemy import select
from sqlalchemy.orm import selectinload,Session
from app.models.providerServices_model import ProviderServicesModel
from app.models.services_model import Services_Model
from app.models.providerLocation_model import ProviderLocationModel
from app.models.providerSlot_model import ProviderSlotModel
from app.models.slot_model import SlotModel



def updateServiceProvider(updates:UpdateProviderProfile,user,db):
    if user.role !='service_provider':
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="you are not authorized to update the profile"
        )
    if user.serviceProvider is not None:
        sp=user.serviceProvider
        updated_user=updates.model_dump(exclude_unset=True)
        for key , value in updated_user.items():
            setattr(sp,key,value)

        db.commit()
        db.refresh(sp)
        details=sp.user
        return{
            "data":sp,
            "message":"Service_provider_updated_Successfully!",
            "status":"success"
        }
    else:
        new_sp=updates.model_dump(exclude_unset=True)
        new_sp["user_id"]=user.id
        new_sp=ServiceProviderModel(**new_sp)
        db.add(new_sp)
        db.commit()
        db.refresh(new_sp)
        details=new_sp.user
        return{
            "data":new_sp,
            "message":"Service_provider_updated_Successfully!",
            "status":"success"
        }

def getSPprofile(user,db):
    if user.role !='service_provider':
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="you are not authorized to update the profile"
        )
    query = select(ServiceProviderModel).options(selectinload(ServiceProviderModel.user)).where(
    ServiceProviderModel.user_id == user.id
    )
    sp = db.execute(query).scalar_one_or_none()
    return {
        "data":sp,
        "message":"Provider Details fetched Successfully !",
        "status":"success"
    }

def addProviderServices(data:addServices,user,db:Session):
    services = db.execute(
        select(Services_Model)
        .where(Services_Model.service_id.in_(data.services))
    ).scalars().all()
    if len(services) != len(set(data.services)):
        raise HTTPException(status_code=400, detail="Invalid service IDs")
    
        # Find already associated services
    existing_ids = set(
        db.execute(
            select(ProviderServicesModel.service_id)
            .where(
                ProviderServicesModel.provider_id == user.serviceProvider.provider_id,
                ProviderServicesModel.service_id.in_(data.services)
            )
        ).scalars().all()
    )
    if len(existing_ids)==len(data.services):
        return{
        "message":"Services Already Added Successfully!",
        "status":"success"
        }
    # Insert only new associations
    new_ids = set(data.services) - existing_ids

    for id in new_ids:
        service=ProviderServicesModel(
            provider_id=user.serviceProvider.provider_id,
            service_id=id
        )
        db.add(service)
    
    db.commit()

    return{
        "message":"Services Added Successfully!",
        "status":"success"
    }

def getAllServices(user,db:Session):
    provider_id=user.serviceProvider.provider_id
    result=[]
    query=select(ProviderServicesModel).where(
        ProviderServicesModel.provider_id==provider_id
    )
    services=db.execute(query).scalars().all()

    for service in services:
        result.append(service.service_id)
    
    return {
        "data":result,
        "message":"Services Fetched Successfully!",
        "status":"success"
    }

def updateLocation(latlong:LatLong,user,db:Session):
    provider_id=user.serviceProvider.provider_id
    query=select(ProviderLocationModel).where(ProviderLocationModel.provider_id==provider_id)
    existing_location=db.execute(query).scalars().first()
    if existing_location is not None:
        existing_location.latitude=latlong.latitude
        existing_location.longitude=latlong.longitude
        db.commit()
        return {
            "data":existing_location,
            "message":"Location Updated Successfully!",
            "status":"success"
        }


    location=ProviderLocationModel(
        provider_id=provider_id,
        latitude=latlong.latitude,
        longitude=latlong.longitude
    )
    db.add(location)
    db.commit()
    db.refresh(location)
    return{
        "data":location,
        "message":"location Updated Successfully!",
        "status":"success"
    }

def selectTimeSlot(data: SlotsInput, db: Session, user):

    provider_id = user.serviceProvider.provider_id

    slot_ids = [slot.slot_id for slot in data.slots]

    # Validate slot IDs against master SlotModel
    query = select(SlotModel).where(
        SlotModel.slot_id.in_(slot_ids)
    )

    valid_slots = db.execute(query).scalars().all()

    valid_ids = {slot.slot_id for slot in valid_slots}

    if len(valid_ids) != len(set(slot_ids)):
        raise HTTPException(
            status_code=400,
            detail="Invalid Slot ID Selected"
        )

    # Fetch slots already assigned to this provider
    query = select(ProviderSlotModel).where(
        ProviderSlotModel.provider_id == provider_id
    )

    provider_slots = db.execute(query).scalars().all()

    existing_pairs = {
        (slot.slot_id, slot.day_of_week)
        for slot in provider_slots
    }

    # Find slots not already assigned for that day
    new_slots = [
        item for item in data.slots
        if (item.slot_id, item.day) not in existing_pairs
    ]

    for item in new_slots:
        db.add(
            ProviderSlotModel(
                provider_id=provider_id,
                slot_id=item.slot_id,
                day_of_week=item.day,
                is_available=item.is_available
            )
        )

    db.commit()

    return {
        "message": "Slots added successfully",
        "status": "success",
        "added_count": len(new_slots)
    }

def getSlots(user,db:Session):
    query=select(ProviderSlotModel).where(ProviderSlotModel.provider_id==user.serviceProvider.provider_id)
    result=db.execute(query).scalars().all()
    return result



