from services.employee import EmployeeService
from fastapi import APIRouter, Depends
from core.database import get_db
from schemas.employee import EmployeeCreate, employeeResponse
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter()
service = EmployeeService()

@router.post("/employee", response_model=employeeResponse)
async def create_user(payload:EmployeeCreate, db= Depends(get_db) ):
    print("abcasdasdsdaasd")
    return await service.create(db, payload)

@router.get("/employee", response_model=list[employeeResponse])
async def get_all(db: AsyncSession=Depends(get_db)):
    return await service.get_all(db)

# @router.get("employee/{id}")