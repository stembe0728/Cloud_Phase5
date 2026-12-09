"""Test suite for employee endpoints."""
import pytest
from fastapi import status


class TestHealthEndpoints:
    """Tests for health check endpoints."""
    
    def test_health_check(self, test_client):
        """Test application health check."""
        response = test_client.get("/health")
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["status"] == "healthy"
        assert "message" in data
    
    def test_db_health_check(self, test_client):
        """Test database health check."""
        response = test_client.get("/health/db")
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert "connected" in data
        assert "message" in data


class TestCreateEmployee:
    """Tests for employee creation."""
    
    def test_create_employee_success(self, test_client, sample_employee_data):
        """Test creating an employee successfully."""
        response = test_client.post("/employees", json=sample_employee_data)
        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["name"] == sample_employee_data["name"]
        assert data["email"] == sample_employee_data["email"]
        assert data["age"] == sample_employee_data["age"]
        assert data["department"] == sample_employee_data["department"]
        assert data["designation"] == sample_employee_data["designation"]
        assert data["salary"] == sample_employee_data["salary"]
        assert "id" in data
        assert "created_at" in data
        assert "updated_at" in data
    
    def test_create_employee_duplicate_email(self, test_client, sample_employee_data):
        """Test creating employee with duplicate email."""
        response1 = test_client.post("/employees", json=sample_employee_data)
        assert response1.status_code == status.HTTP_201_CREATED
        
        response2 = test_client.post("/employees", json=sample_employee_data)
        assert response2.status_code == status.HTTP_409_CONFLICT
        assert "already exists" in response2.json()["detail"]
    
    def test_create_employee_invalid_email(self, test_client):
        """Test creating employee with invalid email."""
        invalid_data = {
            "name": "John Doe",
            "email": "invalid-email",
            "age": 30,
            "department": "Engineering",
            "designation": "Engineer",
            "salary": 100000.0
        }
        response = test_client.post("/employees", json=invalid_data)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY
    
    def test_create_employee_invalid_age(self, test_client):
        """Test creating employee with invalid age."""
        invalid_data = {
            "name": "John Doe",
            "email": "john@example.com",
            "age": 15,  # Too young
            "department": "Engineering",
            "designation": "Engineer",
            "salary": 100000.0
        }
        response = test_client.post("/employees", json=invalid_data)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY
    
    def test_create_employee_invalid_salary(self, test_client):
        """Test creating employee with invalid salary."""
        invalid_data = {
            "name": "John Doe",
            "email": "john@example.com",
            "age": 30,
            "department": "Engineering",
            "designation": "Engineer",
            "salary": -10000.0  # Negative salary
        }
        response = test_client.post("/employees", json=invalid_data)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY
    
    def test_create_employee_missing_field(self, test_client):
        """Test creating employee with missing required field."""
        incomplete_data = {
            "name": "John Doe",
            "email": "john@example.com",
            # Missing age, department, designation, salary
        }
        response = test_client.post("/employees", json=incomplete_data)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


class TestGetEmployees:
    """Tests for retrieving employees."""
    
    def test_get_all_employees_empty(self, test_client):
        """Test retrieving employees when none exist."""
        response = test_client.get("/employees")
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 0
    
    def test_get_all_employees_multiple(self, test_client, sample_employee_data, sample_employee_data_2):
        """Test retrieving multiple employees."""
        # Create two employees
        response1 = test_client.post("/employees", json=sample_employee_data)
        assert response1.status_code == status.HTTP_201_CREATED
        
        response2 = test_client.post("/employees", json=sample_employee_data_2)
        assert response2.status_code == status.HTTP_201_CREATED
        
        # Retrieve all employees
        response = test_client.get("/employees")
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 2
    
    def test_get_employees_with_pagination(self, test_client, sample_employee_data, sample_employee_data_2):
        """Test retrieving employees with pagination."""
        test_client.post("/employees", json=sample_employee_data)
        test_client.post("/employees", json=sample_employee_data_2)
        
        response = test_client.get("/employees?skip=0&limit=1")
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert len(data) == 1


class TestGetEmployeeById:
    """Tests for retrieving a specific employee."""
    
    def test_get_employee_by_id_success(self, test_client, sample_employee_data):
        """Test retrieving an employee by ID."""
        # Create an employee
        create_response = test_client.post("/employees", json=sample_employee_data)
        assert create_response.status_code == status.HTTP_201_CREATED
        employee_id = create_response.json()["id"]
        
        # Retrieve the employee
        response = test_client.get(f"/employees/{employee_id}")
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["id"] == employee_id
        assert data["name"] == sample_employee_data["name"]
        assert data["email"] == sample_employee_data["email"]
    
    def test_get_employee_by_id_not_found(self, test_client):
        """Test retrieving a non-existent employee."""
        response = test_client.get("/employees/9999")
        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert "not found" in response.json()["detail"]


class TestUpdateEmployee:
    """Tests for updating employees."""
    
    def test_update_employee_full(self, test_client, sample_employee_data):
        """Test updating all fields of an employee."""
        # Create an employee
        create_response = test_client.post("/employees", json=sample_employee_data)
        employee_id = create_response.json()["id"]
        
        # Update the employee
        update_data = {
            "name": "Updated Name",
            "email": "updated@example.com",
            "age": 35,
            "department": "Sales",
            "designation": "Sales Manager",
            "salary": 150000.0
        }
        response = test_client.put(f"/employees/{employee_id}", json=update_data)
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["name"] == update_data["name"]
        assert data["email"] == update_data["email"]
        assert data["age"] == update_data["age"]
    
    def test_update_employee_partial(self, test_client, sample_employee_data):
        """Test updating only specific fields of an employee."""
        # Create an employee
        create_response = test_client.post("/employees", json=sample_employee_data)
        employee_id = create_response.json()["id"]
        original_email = create_response.json()["email"]
        
        # Update only name
        update_data = {"name": "Updated Name"}
        response = test_client.put(f"/employees/{employee_id}", json=update_data)
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["name"] == "Updated Name"
        assert data["email"] == original_email  # Unchanged
    
    def test_update_employee_not_found(self, test_client):
        """Test updating a non-existent employee."""
        update_data = {"name": "Updated Name"}
        response = test_client.put("/employees/9999", json=update_data)
        assert response.status_code == status.HTTP_404_NOT_FOUND
    
    def test_update_employee_duplicate_email(self, test_client, sample_employee_data, sample_employee_data_2):
        """Test updating employee with duplicate email."""
        # Create two employees
        response1 = test_client.post("/employees", json=sample_employee_data)
        employee_id_1 = response1.json()["id"]
        
        response2 = test_client.post("/employees", json=sample_employee_data_2)
        
        # Try to update first employee with second employee's email
        update_data = {"email": sample_employee_data_2["email"]}
        response = test_client.put(f"/employees/{employee_id_1}", json=update_data)
        assert response.status_code == status.HTTP_409_CONFLICT


class TestDeleteEmployee:
    """Tests for deleting employees."""
    
    def test_delete_employee_success(self, test_client, sample_employee_data):
        """Test deleting an employee."""
        # Create an employee
        create_response = test_client.post("/employees", json=sample_employee_data)
        employee_id = create_response.json()["id"]
        
        # Delete the employee
        response = test_client.delete(f"/employees/{employee_id}")
        assert response.status_code == status.HTTP_204_NO_CONTENT
        
        # Verify employee is deleted
        get_response = test_client.get(f"/employees/{employee_id}")
        assert get_response.status_code == status.HTTP_404_NOT_FOUND
    
    def test_delete_employee_not_found(self, test_client):
        """Test deleting a non-existent employee."""
        response = test_client.delete("/employees/9999")
        assert response.status_code == status.HTTP_404_NOT_FOUND


class TestIntegrationScenarios:
    """Integration tests for complete workflows."""
    
    def test_complete_crud_workflow(self, test_client, sample_employee_data):
        """Test a complete CRUD workflow."""
        # Create
        create_response = test_client.post("/employees", json=sample_employee_data)
        assert create_response.status_code == status.HTTP_201_CREATED
        employee_id = create_response.json()["id"]
        
        # Read
        get_response = test_client.get(f"/employees/{employee_id}")
        assert get_response.status_code == status.HTTP_200_OK
        
        # Update
        update_data = {"salary": 125000.0}
        update_response = test_client.put(f"/employees/{employee_id}", json=update_data)
        assert update_response.status_code == status.HTTP_200_OK
        assert update_response.json()["salary"] == 125000.0
        
        # Delete
        delete_response = test_client.delete(f"/employees/{employee_id}")
        assert delete_response.status_code == status.HTTP_204_NO_CONTENT
    
    def test_multiple_operations(self, test_client, sample_employee_data, sample_employee_data_2):
        """Test multiple sequential operations."""
        # Create multiple employees
        response1 = test_client.post("/employees", json=sample_employee_data)
        response2 = test_client.post("/employees", json=sample_employee_data_2)
        
        # Get all employees
        response = test_client.get("/employees")
        assert len(response.json()) == 2
        
        # Delete one
        employee_id = response1.json()["id"]
        test_client.delete(f"/employees/{employee_id}")
        
        # Verify count
        response = test_client.get("/employees")
        assert len(response.json()) == 1
