from sqlalchemy import Column, Date, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship
from database import Base


class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False, unique=True)
    floor = Column(Integer, nullable=False)
    budget = Column(Integer(), nullable=False)
    doctors = relationship("Doctor", back_populates="department")


class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True)
    full_name = Column(String(100), nullable=False)
    specialization = Column(String(100), nullable=False)
    salary = Column(Integer(), nullable=False)
    department_id = Column(Integer, ForeignKey("departments.id"), nullable=False)
    department = relationship("Department", back_populates="doctors")
    operations = relationship("Operation", back_populates="doctor")


class Operation(Base):
    __tablename__ = "operations"

    id = Column(Integer, primary_key=True)
    name = Column(String(200), nullable=False)
    operation_date = Column(Date, nullable=False)
    cost = Column(Integer(), nullable=False)
    doctor_id = Column(Integer, ForeignKey("doctors.id"), nullable=False)
    description = Column(Text, nullable=True)
    doctor = relationship("Doctor", back_populates="operations")
