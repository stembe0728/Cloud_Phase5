"""Pydantic schemas for request/response validation."""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


class EmployeeBase(BaseModel):
    """Base employee schema with common fields."""
    name: str = Field(..., min_length=1, max_length=255, description="Employee name")
    email: EmailStr = Field(..., description="Unique employee email")
    age: int = Field(..., ge=18, le=100, description="Employee age (18-100)")
    department: str = Field(..., min_length=1, max_length=255, description="Department name")
    designation: str = Field(..., min_length=1, max_length=255, description="Job designation")
    salary: float = Field(..., gt=0, description="Salary (must be positive)")


class EmployeeCreate(EmployeeBase):
    """Schema for creating a new employee."""
    pass


class EmployeeUpdate(BaseModel):
    """Schema for updating employee details."""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    email: Optional[EmailStr] = None
    age: Optional[int] = Field(None, ge=18, le=100)
    department: Optional[str] = Field(None, min_length=1, max_length=255)
    designation: Optional[str] = Field(None, min_length=1, max_length=255)
    salary: Optional[float] = Field(None, gt=0)


class EmployeeResponse(EmployeeBase):
    """Schema for employee response."""
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class HealthResponse(BaseModel):
    """Schema for health check response."""
    status: str
    message: Optional[str] = None


class DatabaseHealthResponse(BaseModel):
    """Schema for database health check response."""
    connected: bool
    message: str
    error: Optional[str] = None
