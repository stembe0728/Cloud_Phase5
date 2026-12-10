import React, { useState, useEffect } from 'react';
import Navigation from './components/Navigation';
import Dashboard from './pages/Dashboard';
import EmployeesList from './pages/EmployeesList';
import EmployeeForm from './pages/EmployeeForm';
import './App.css';

function App() {
  const [currentPage, setCurrentPage] = useState('dashboard');
  const [editingEmployee, setEditingEmployee] = useState(null);

  const handleNavigate = (page) => {
    window.scrollTo(0, 0);
    setCurrentPage(page);
    setEditingEmployee(null);
  };

  const handleAddEmployee = () => {
    setCurrentPage('add-employee');
  };

  const handleEditEmployee = (employee) => {
    setEditingEmployee(employee);
    setCurrentPage('edit-employee');
  };

  const handleFormSuccess = () => {
    setCurrentPage('employees');
    setEditingEmployee(null);
  };

  const handleFormCancel = () => {
    setCurrentPage('employees');
    setEditingEmployee(null);
  };

  return (
    <div className="app">
      <Navigation onNavigate={handleNavigate} currentPage={currentPage} />
      <main className="main-content">
        {currentPage === 'dashboard' && <Dashboard onNavigate={handleNavigate} />}
        {currentPage === 'employees' && (
          <EmployeesList onEdit={handleEditEmployee} onAddClick={handleAddEmployee} />
        )}
        {currentPage === 'add-employee' && (
          <EmployeeForm isEditing={false} onSuccess={handleFormSuccess} onCancel={handleFormCancel} />
        )}
        {currentPage === 'edit-employee' && (
          <EmployeeForm
            isEditing={true}
            employeeToEdit={editingEmployee}
            onSuccess={handleFormSuccess}
            onCancel={handleFormCancel}
          />
        )}
      </main>
    </div>
  );
}

export default App;
