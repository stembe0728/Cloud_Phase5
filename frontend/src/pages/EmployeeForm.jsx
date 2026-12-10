import React, { useState, useEffect, useCallback } from 'react';
import { employeeAPI } from '../services/api';
import { Toast } from '../components/ui';

const empty = { name: '', email: '', age: '', department: '', designation: '', salary: '' };

const fields = [
  { name: 'name', label: 'Full name', type: 'text', placeholder: 'Jane Doe' },
  { name: 'email', label: 'Email', type: 'email', placeholder: 'jane@company.com' },
  { name: 'department', label: 'Department', type: 'text', placeholder: 'e.g., Engineering' },
  { name: 'designation', label: 'Designation', type: 'text', placeholder: 'e.g., Software Engineer' },
  { name: 'age', label: 'Age', type: 'number', placeholder: '18–100', min: 18, max: 100 },
  { name: 'salary', label: 'Annual salary (USD)', type: 'number', placeholder: '75000', min: 0, step: '0.01' },
];

function validate(d) {
  const e = {};
  if (!d.name.trim()) e.name = 'Name is required';
  else if (d.name.length > 255) e.name = 'Name must be less than 255 characters';

  if (!d.email.trim()) e.email = 'Email is required';
  else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(d.email)) e.email = 'Please enter a valid email address';

  const age = parseInt(d.age, 10);
  if (!d.age) e.age = 'Age is required';
  else if (isNaN(age) || age < 18 || age > 100) e.age = 'Age must be between 18 and 100';

  if (!d.department.trim()) e.department = 'Department is required';
  else if (d.department.length > 255) e.department = 'Department must be less than 255 characters';

  if (!d.designation.trim()) e.designation = 'Designation is required';
  else if (d.designation.length > 255) e.designation = 'Designation must be less than 255 characters';

  const salary = parseFloat(d.salary);
  if (!d.salary) e.salary = 'Salary is required';
  else if (isNaN(salary) || salary <= 0) e.salary = 'Salary must be a positive number';
  return e;
}

function EmployeeForm({ isEditing = false, employeeToEdit = null, onSuccess, onCancel }) {
  const [formData, setFormData] = useState(empty);
  const [errors, setErrors] = useState({});
  const [loading, setLoading] = useState(false);
  const [toast, setToast] = useState(null);

  useEffect(() => {
    setErrors({});
    if (isEditing && employeeToEdit) {
      setFormData({
        name: employeeToEdit.name || '',
        email: employeeToEdit.email || '',
        age: employeeToEdit.age ?? '',
        department: employeeToEdit.department || '',
        designation: employeeToEdit.designation || '',
        salary: employeeToEdit.salary ?? '',
      });
    } else {
      setFormData(empty);
    }
  }, [isEditing, employeeToEdit]);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((p) => ({ ...p, [name]: value }));
    if (errors[name]) setErrors((p) => ({ ...p, [name]: '' }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const found = validate(formData);
    setErrors(found);
    if (Object.keys(found).length) {
      setToast({ message: 'Please fix the highlighted fields', type: 'error' });
      return;
    }

    const payload = {
      name: formData.name.trim(),
      email: formData.email.trim(),
      age: parseInt(formData.age, 10),
      department: formData.department.trim(),
      designation: formData.designation.trim(),
      salary: parseFloat(formData.salary),
    };

    try {
      setLoading(true);
      if (isEditing && employeeToEdit) await employeeAPI.update(employeeToEdit.id, payload);
      else await employeeAPI.create(payload);
      setToast({ message: isEditing ? 'Employee updated' : 'Employee added', type: 'success' });
      setTimeout(() => onSuccess && onSuccess(), 600);
    } catch (error) {
      console.error('Error saving employee:', error);
      const detail = error.response?.data?.detail;
      setToast({
        message: typeof detail === 'string' ? detail : 'Failed to save employee',
        type: 'error',
      });
      setLoading(false);
    }
  };

  const closeToast = useCallback(() => setToast(null), []);

  return (
    <div className="page">
      <div className="page-header">
        <div>
          <h2>{isEditing ? 'Edit Employee' : 'Add New Employee'}</h2>
          <p>{isEditing ? 'Update employee information' : 'Create a new employee record'}</p>
        </div>
      </div>

      <form className="card card-pad form-card" onSubmit={handleSubmit} noValidate>
        <div className="form-grid">
          {fields.map((f) => (
            <div className="form-group" key={f.name}>
              <label htmlFor={f.name}>{f.label} <span className="req">*</span></label>
              <input
                id={f.name}
                name={f.name}
                type={f.type}
                value={formData[f.name]}
                onChange={handleChange}
                placeholder={f.placeholder}
                min={f.min}
                max={f.max}
                step={f.step}
                className={errors[f.name] ? 'input-error' : ''}
                aria-invalid={!!errors[f.name]}
              />
              {errors[f.name] && <span className="error-message">{errors[f.name]}</span>}
            </div>
          ))}
        </div>

        <div className="form-actions">
          <button type="button" className="btn btn-secondary" onClick={onCancel} disabled={loading}>Cancel</button>
          <button type="submit" className="btn btn-primary" disabled={loading}>
            {loading && <span className="spinner sm" />}
            {loading ? 'Saving…' : isEditing ? 'Update Employee' : 'Add Employee'}
          </button>
        </div>
      </form>

      <Toast toast={toast} onClose={closeToast} />
    </div>
  );
}

export default EmployeeForm;
