from typing import Union
from fastapi import FastAPI
from enum import Enum
from api.v1.router import api_router
from config import settings

def create_application() -> FastAPI:
    application = FastAPI(
         title=settings.PROJECT_NAME,
          description=settings.PROJECT_DESCRIPTION or "Smart invenoy project",
          version=settings.PROJECT_VERSION,
          debug=True
    )
    application.include_router(api_router, prefix=settings.API_V1_PREFIX)
                
    return application

app = create_application()