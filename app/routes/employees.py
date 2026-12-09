"""Employee routes."""
import logging
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.database import get_db
from app import crud
from app.schemas import EmployeeCreate, EmployeeUpdate, EmployeeResponse

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/employees", tags=["employees"])


@router.post(
    "",
    response_model=EmployeeResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new employee"
)
def create_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new employee.
    
    **Request Body:**
    - name: Employee's full name (required)
    - email: Unique email address (required)
    - age: Age between 18 and 100 (required)
    - department: Department name (required)
    - designation: Job title (required)
    - salary: Annual salary (required, must be positive)
    
    **Returns:**
    - 201: Employee created successfully
    - 422: Invalid input data
    - 409: Email already exists
    """
    try:
        return crud.create_employee(db, employee)
    except IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Email '{employee.email}' already exists"
        )


@router.get(
    "",
    response_model=list[EmployeeResponse],
    summary="Retrieve all employees"
)
def get_all_employees(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Retrieve all employees with optional pagination.
    
    **Query Parameters:**
    - skip: Number of records to skip (default: 0)
    - limit: Maximum number of records to return (default: 100)
    
    **Returns:**
    - 200: List of employees
    """
    return crud.get_all_employees(db, skip=skip, limit=limit)


@router.get(
    "/{employee_id}",
    response_model=EmployeeResponse,
    summary="Retrieve an employee by ID"
)
def get_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):
    """
    Retrieve a specific employee by ID.
    
    **Path Parameters:**
    - employee_id: Unique employee identifier
    
    **Returns:**
    - 200: Employee details
    - 404: Employee not found
    """
    db_employee = crud.get_employee(db, employee_id)
    if not db_employee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Employee with ID {employee_id} not found"
        )
    return db_employee


@router.put(
    "/{employee_id}",
    response_model=EmployeeResponse,
    summary="Update employee details"
)
def update_employee(
    employee_id: int,
    employee_update: EmployeeUpdate,
    db: Session = Depends(get_db)
):
    """
    Update employee details. Only provided fields are updated.
    
    **Path Parameters:**
    - employee_id: Unique employee identifier
    
    **Request Body:**
    - name: Employee's full name (optional)
    - email: Unique email address (optional)
    - age: Age between 18 and 100 (optional)
    - department: Department name (optional)
    - designation: Job title (optional)
    - salary: Annual salary (optional, must be positive)
    
    **Returns:**
    - 200: Employee updated successfully
    - 404: Employee not found
    - 409: Email already exists
    - 422: Invalid input data
    """
    db_employee = crud.get_employee(db, employee_id)
    if not db_employee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Employee with ID {employee_id} not found"
        )
    
    try:
        return crud.update_employee(db, employee_id, employee_update)
    except IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already exists"
        )


@router.delete(
    "/{employee_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete an employee"
)
def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):
    """
    Delete an employee by ID.
    
    **Path Parameters:**
    - employee_id: Unique employee identifier
    
    **Returns:**
    - 204: Employee deleted successfully
    - 404: Employee not found
    """
    deleted = crud.delete_employee(db, employee_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Employee with ID {employee_id} not found"
        )
    return None
