from pydantic import BaseModel, EmailStr

class EmployeeCreate(BaseModel):
    name: str
    email: EmailStr
    designation: str | None = None

class employeeResponse(EmployeeCreate):
    id: int
    class Config:
        from_attributes = True

