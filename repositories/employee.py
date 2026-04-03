from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from models.employee import Employee

class EmployeeRepositories:
    async def create(
            self, db:AsyncSession,
            data: dict
            ):
        print("test 1")
        employee = Employee(**data.model_dump())
        db.add(employee)
        await db.commit()
        await db.refresh(employee)
        return employee
    
    async def get_all(self, db: AsyncSession):
        result = await db.execute(select(Employee))
        print(result)
        return result.scalars().all()
    
    async def get_object_by_id(self, db: AsyncSession, id:int):
        result = db.execute(select(Employee).where(Employee.id==id))
        return result.scalar_one_or_none()
    