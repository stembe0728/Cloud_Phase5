"""CRUD operations for employees."""
import logging
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.models import Employee
from app.schemas import EmployeeCreate, EmployeeUpdate

logger = logging.getLogger(__name__)


def create_employee(db: Session, employee: EmployeeCreate) -> Employee:
    """
    Create a new employee.
    Raises IntegrityError if email already exists.
    """
    db_employee = Employee(**employee.model_dump())
    db.add(db_employee)
    try:
        db.commit()
        db.refresh(db_employee)
        logger.info(f"Employee created: {db_employee.id}")
        return db_employee
    except IntegrityError as e:
        db.rollback()
        logger.error(f"Email already exists: {employee.email}")
        raise


def get_employee(db: Session, employee_id: int) -> Employee | None:
    """Retrieve an employee by ID."""
    return db.query(Employee).filter(Employee.id == employee_id).first()


def get_all_employees(db: Session, skip: int = 0, limit: int = 100) -> list[Employee]:
    """Retrieve all employees with pagination."""
    return db.query(Employee).offset(skip).limit(limit).all()


def update_employee(db: Session, employee_id: int, employee_update: EmployeeUpdate) -> Employee | None:
    """
    Update an employee's details.
    Only updates fields that are provided (not None).
    """
    db_employee = db.query(Employee).filter(Employee.id == employee_id).first()
    if not db_employee:
        return None
    
    update_data = employee_update.model_dump(exclude_unset=True)
    
    try:
        for field, value in update_data.items():
            setattr(db_employee, field, value)
        db.commit()
        db.refresh(db_employee)
        logger.info(f"Employee updated: {employee_id}")
        return db_employee
    except IntegrityError as e:
        db.rollback()
        logger.error(f"Error updating employee {employee_id}: {str(e)}")
        raise


def delete_employee(db: Session, employee_id: int) -> bool:
    """
    Delete an employee by ID.
    Returns True if deleted, False if not found.
    """
    db_employee = db.query(Employee).filter(Employee.id == employee_id).first()
    if not db_employee:
        return False
    
    db.delete(db_employee)
    db.commit()
    logger.info(f"Employee deleted: {employee_id}")
    return True


def get_employee_by_email(db: Session, email: str) -> Employee | None:
    """Retrieve an employee by email."""
    return db.query(Employee).filter(Employee.email == email).first()
