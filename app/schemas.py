from pydantic import BaseModel

class EmployeeSchema(BaseModel):
    id: int
    name: str
    role: str
    department: str
    salary: int
    email: str
    location: str

    class Config:
        from_attributes = True