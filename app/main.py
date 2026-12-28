from fastapi import FastAPI
from app.database.base import Base
from app.database.connection import engine
from contextlib import asynccontextmanager
from app.core.redis import redis_client
from app.router import user_router,service_provider_router,category_router,services_router,admin_router
from app.models.serviceProvider_model import ServiceProviderModel
from app.models.user_model import UserModel
from app.models.providerLocation_model import ProviderLocationModel
from app.models.services_model import Services_Model
from app.models.serviceCategory_model import ServiceCategoryModel
from app.models.providerServices_model import ProviderServicesModel


@asynccontextmanager
async def lifespan(app: FastAPI):
    await redis_client.ping()
    print("Redis connected")

    yield

    await redis_client.aclose()

app = FastAPI(lifespan=lifespan)


Base.metadata.create_all(bind=engine)


@app.get('/root')
def get_root():
    return {"health":"ok"}

app.include_router(user_router.router,prefix="/api/v1")
app.include_router(service_provider_router.router,prefix="/api/v1")
app.include_router(category_router.router,prefix="/api/v1")
app.include_router(services_router.router,prefix="/api/v1")
app.include_router(admin_router.router,prefix="/api/v1")
