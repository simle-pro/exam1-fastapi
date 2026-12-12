from datetime import date

from pydantic import BaseModel, ConfigDict, Field, field_validator


class DepartmentCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    floor: int = Field(ge=1)
    budget: int = Field(ge=0)

class DepartmentResponse(DepartmentCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)





class DoctorCreate(BaseModel):
    full_name: str = Field(min_length=3, max_length=100)
    specialization: str = Field(min_length=1, max_length=100)
    salary: int = Field(gt=0)
    department_id: int = Field(gt=0)

    @field_validator("full_name", mode="before")
    @classmethod
    def validate_full_name(cls, value):
        if not isinstance(value, str):
            raise ValueError("Имя должно быть строкой")

        value = value.strip()

        if not value or not value[0].isalpha():
            raise ValueError("Имя должно начинаться с буквы")

        return value


class DoctorShort(DoctorCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)


class DoctorResponse(DoctorShort):
    department: DepartmentResponse


class DoctorDetail(DoctorResponse):
    operations_count: int
    total_cost: int


class DepartmentWithDoctors(DepartmentResponse):
    doctors: list[DoctorShort]




class OperationCreate(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    operation_date: date
    cost: int = Field(gt=0)
    doctor_id: int = Field(gt=0)
    description: str | None = None


class OperationResponse(OperationCreate):
    id: int
    doctor: DoctorResponse

    model_config = ConfigDict(from_attributes=True)


class OperationPage(BaseModel):
    total: int
    page: int
    size: int
    pages: int
    results: list[OperationResponse]
