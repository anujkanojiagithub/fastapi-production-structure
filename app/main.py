from fastapi import FastAPI
from core.config import settings
from app.api.v1.endpoints.employee import router as employee_router

app = FastAPI(title="Contesso")

app.include_router(employee_router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"message": f"{settings.DATABASE_URL}Contesso API Running"}