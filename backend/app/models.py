from sqlalchemy import Column, String, DateTime, Text, Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid
from .db import Base

class User(Base):
    __tablename__ = "users"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String(320), unique=True, nullable=False)
    password_hash = Column(Text, nullable=False)
    role = Column(String(32), default="manager")
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Vehicle(Base):
    __tablename__ = "vehicles"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    unit_no = Column(String(64), unique=True, nullable=False)
    vin = Column(String(64))
    make = Column(String(64))
    model = Column(String(64))
    year = Column(Integer)
    status = Column(String(32), default="in_service")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
