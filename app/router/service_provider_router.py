from fastapi import APIRouter,Depends,HTTPException,status
from app.auth.auth import get_current_user
from app.schema.provider_schema import UpdateProviderProfile,UpdateResponse,addServices,LatLong,SlotsInput
from app.models.serviceProvider_model import ServiceProviderModel
from app.database.connection import get_db
from app.services.service_provider_service import updateServiceProvider,getSPprofile,addProviderServices,getAllServices,updateLocation,selectTimeSlot,getSlots
from sqlalchemy.orm import Session

router=APIRouter(prefix="/service_provider",tags=["Service Provider"])

@router.post("/update-profile",status_code=status.HTTP_200_OK,response_model=UpdateResponse)
def updateProfile(updates:UpdateProviderProfile,user=Depends(get_current_user),db=Depends(get_db)):
    return updateServiceProvider(updates,user,db)

@router.get("/profile",status_code=status.HTTP_200_OK,response_model=UpdateResponse)
def getProfile(user=Depends(get_current_user),db=Depends(get_db)):
    return getSPprofile(user,db)

@router.post("/add-services")
def add_Services(services:addServices,user=Depends(get_current_user),db=Depends(get_db)):
    return addProviderServices(services,user,db)

@router.get("/get-services")
def get_services(user=Depends(get_current_user),db:Session=Depends(get_db)):
    return getAllServices(user,db)

@router.post("/update-location")
def update_Location(latlong:LatLong,user=Depends(get_current_user),db=Depends(get_db)):
    return updateLocation(latlong,user,db)
    
@router.post("/select-time-slot")
def select_time_slots(data:SlotsInput,db=Depends(get_db),user=Depends(get_current_user)):
    return selectTimeSlot(data,db,user)


@router.get('/get-slots')
def get_slots(db=Depends(get_db),user=Depends(get_current_user)):
    return getSlots(user,db)