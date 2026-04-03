from repositories.employee import EmployeeRepositories
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException
from core.database import get_db


class EmployeeService:
    def __init__(self):
        self.repo = EmployeeRepositories()

    async def get_all(self, db: AsyncSession):
        return await self.repo.get_all(db=db)
    
    async def get_by_id(self, db, id ):
        emp =  await self.repo.get_object_by_id(db, id)
        if not emp:
            raise HTTPException(status_code=400, detail="employee not found")
    async def create(self, db, data):
        return await self.repo.create(db, data)
