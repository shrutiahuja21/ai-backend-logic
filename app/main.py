from fastapi import FastAPI
from app.api.v1.router import api_router
from app.core.config import settings
from app.core.logging import setup_logging
from app.core.middleware import setup_middleware


def create_app() -> FastAPI:
    setup_logging()
    
    app = FastAPI(
        title=settings.PROJECT_NAME,
        openapi_url=f"{settings.API_V1_STR}/openapi.json",
    )
    
    setup_middleware(app)
    
    app.include_router(api_router, prefix=settings.API_V1_STR)
    
    return app


app = create_app()


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
