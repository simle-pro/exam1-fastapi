from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session, selectinload
from database import get_db
import models
import schemas
app = FastAPI()



@app.post("/departments/",response_model=schemas.DepartmentResponse,)
def create_department(
    data: schemas.DepartmentCreate,
    db: Session = Depends(get_db),):
    existing = (
        db.query(models.Department).filter(models.Department.name == data.name).first())
    if existing:
        raise HTTPException(status_code=400,detail="такое отделение уже есть",)

    department = models.Department(**data.model_dump())
    db.add(department)
    db.commit()
    db.refresh(department)
    return department


@app.get("/departments/", response_model=list[schemas.DepartmentResponse])
def get_departments(db: Session = Depends(get_db)):
    return db.query(models.Department).all()


@app.get("/departments/{department_id}",response_model=schemas.DepartmentWithDoctors,)
def get_department_by_id(department_id: int, db: Session = Depends(get_db)):
    department = (db.query(models.Department).options(selectinload(models.Department.doctors))
                  .filter(models.Department.id == department_id).first())
    if department is None:
        raise HTTPException(status_code=404,detail="Отделение такое нету или ненайдено",)
    return department


@app.put("/departments/{department_id}", response_model=schemas.DepartmentResponse)
def update_department(
    department_id: int,
    data: schemas.DepartmentCreate,
    db: Session = Depends(get_db),
):
    department = db.get(models.Department, department_id)
    if department is None:
        raise HTTPException(status_code=404, detail="Отделение не найдено")
    department.name = data.name
    department.floor = data.floor
    department.budget = data.budget
    db.commit()
    db.refresh(department)
    return department





@app.delete("/departments/{department_id}")
def delete_department(department_id: int, db: Session = Depends(get_db)):
    department = db.get(models.Department, department_id)
    if department is None:
        raise HTTPException(status_code=404, detail="Отделение нету")
    db.delete(department)
    db.commit()
    return {"otwet": "Отделение удалено"}












@app.post("/doctors/", response_model=schemas.DoctorResponse)
def create_doctor(
    data: schemas.DoctorCreate,
    db: Session = Depends(get_db),
):
    department = db.get(models.Department, data.department_id)
    if department is None:
        raise HTTPException(status_code=404, detail="Отделение не найдено")

    doctor = models.Doctor(**data.model_dump())
    db.add(doctor)
    db.commit()
    db.refresh(doctor)
    return doctor

@app.post("/doctors/", response_model=schemas.DoctorResponse)
def create_doctor(data: schemas.DoctorCreate,db: Session = Depends(get_db),):
    department = db.get(models.Department, data.department_id)
    if department is None:
        raise HTTPException(status_code=404, detail="Отделение нету пожалуста повторите попытку")
    doctor = models.Doctor(**data.model_dump())
    db.add(doctor)
    db.commit()
    db.refresh(doctor)
    return doctor


@app.get("/doctors/", response_model=list[schemas.DoctorResponse])
def get_doctors(db: Session = Depends(get_db)):
    return db.query(models.Doctor).all()


@app.get("/doctors/{doctor_id}", response_model=schemas.DoctorResponse)
def get_doctor_by_id(doctor_id: int, db: Session = Depends(get_db)):
    doctor = db.get(models.Doctor, doctor_id)
    if doctor is None:
        raise HTTPException(status_code=404, detail="Врач такого нету алэ")
    return doctor




@app.put("/doctors/{doctor_id}", response_model=schemas.DoctorResponse)
def update_doctor(doctor_id: int,data: schemas.DoctorCreate,db: Session = Depends(get_db),):
    doctor = db.get(models.Doctor, doctor_id)
    if doctor is None:
        raise HTTPException(status_code=404, detail="Врача такого нету брух")
    department = db.get(models.Department, data.department_id)
    if department is None:
        raise HTTPException(status_code=404, detail="Отделение твакого нету, ты ошибся")
    doctor.full_name = data.full_name
    doctor.specialization = data.specialization
    doctor.salary = data.salary
    doctor.department = department

    db.commit()
    db.refresh(doctor)
    return doctor



@app.delete("/doctors/{doctor_id}")
def delete_doctor(doctor_id: int, db: Session = Depends(get_db)):
    doctor = db.get(models.Doctor, doctor_id)
    if doctor is None:
        raise HTTPException(status_code=404, detail="Врач не найден, создай снаало враача !!!")
    if doctor.operations:
        raise HTTPException(status_code=404, detail="У врача есть операции, не мешай ему!")
    db.delete(doctor)
    db.commit()
    return {"otwet": "Врач удалён из жизни"}









@app.post("/operations/", response_model=schemas.OperationResponse)
def create_operation(data: schemas.OperationCreate,db: Session = Depends(get_db),):
    doctor = db.get(models.Doctor, data.doctor_id)
    if doctor is None:
        raise HTTPException(status_code=404, detail="Врача такого нетуyyyyy")
    operation = models.Operation(**data.model_dump())
    db.add(operation)
    db.commit()
    db.refresh(operation)
    return operation




@app.get("/operations/", response_model=list[schemas.OperationResponse])
def get_operations(db: Session = Depends(get_db)):
    return db.query(models.Operation).all()


@app.get("/operations/{operation_id}", response_model=schemas.OperationResponse)
def get_operation_by_id(operation_id: int, db: Session = Depends(get_db)):
    operation = db.get(models.Operation, operation_id)
    if operation is None:
        raise HTTPException(status_code=404, detail="Операции такого нет славобогу")
    return operation


@app.put("/operations/{operation_id}", response_model=schemas.OperationResponse)
def update_operation(operation_id: int,data: schemas.OperationCreate,db: Session = Depends(get_db),):
    operation = db.get(models.Operation, operation_id)
    if operation is None:
        raise HTTPException(status_code=404, detail="Ввша операция  не найдена,")
    doctor = db.get(models.Doctor, data.doctor_id)
    if doctor is None:
        raise HTTPException(status_code=404, detail="Врач не найден, найдите его")
    
    operation.name = data.name
    operation.operation_date = data.operation_date
    operation.cost = data.cost
    operation.description = data.description
    operation.doctor = doctor
    db.commit()
    db.refresh(operation)
    return operation



@app.delete("/operations/{operation_id}")
def delete_operation(operation_id: int, db: Session = Depends(get_db)):
    operation = db.get(models.Operation, operation_id)
    if operation is None:
        raise HTTPException(status_code=404, detail="Такой операции нету, не беспокойтесь")
    db.delete(operation)
    db.commit()
    return {"otwet": "Операция удалена, вам больше нечего удалят "}



