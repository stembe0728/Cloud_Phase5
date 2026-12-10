import React, { useState, useEffect, useMemo, useCallback } from 'react';
import { employeeAPI } from '../services/api';
import { Icon, Avatar, Modal, Toast, formatSalary } from '../components/ui';

const columns = [
  { key: 'name', label: 'Employee' },
  { key: 'department', label: 'Department' },
  { key: 'designation', label: 'Designation' },
  { key: 'age', label: 'Age' },
  { key: 'salary', label: 'Salary' },
];

function EmployeesList({ onEdit, onAddClick, refreshTrigger }) {
  const [employees, setEmployees] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [toast, setToast] = useState(null);
  const [query, setQuery] = useState('');
  const [dept, setDept] = useState('');
  const [sort, setSort] = useState({ key: 'name', dir: 1 });
  const [viewing, setViewing] = useState(null);
  const [deleting, setDeleting] = useState(null);
  const [busy, setBusy] = useState(false);

  const fetchEmployees = async () => {
    try {
      setLoading(true);
      setError(null);
      setEmployees(await employeeAPI.getAll(0, 1000));
    } catch (err) {
      console.error('Error fetching employees:', err);
      setError('Failed to load employees. Please check the backend connection.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { fetchEmployees(); }, [refreshTrigger]);

  const confirmDelete = async () => {
    setBusy(true);
    try {
      await employeeAPI.delete(deleting.id);
      setToast({ message: `${deleting.name} was deleted`, type: 'success' });
      setDeleting(null);
      fetchEmployees();
    } catch (err) {
      console.error('Error deleting employee:', err);
      setToast({ message: 'Failed to delete employee', type: 'error' });
    } finally {
      setBusy(false);
    }
  };

  const departments = useMemo(() => [...new Set(employees.map((e) => e.department))].sort(), [employees]);

  const rows = useMemo(() => {
    const q = query.trim().toLowerCase();
    return employees
      .filter((e) => (!dept || e.department === dept) &&
        (!q || [e.name, e.email, e.department, e.designation].some((v) => String(v).toLowerCase().includes(q))))
      .sort((a, b) => {
        const x = a[sort.key], y = b[sort.key];
        const r = typeof x === 'number' ? x - y : String(x).localeCompare(String(y));
        return r * sort.dir;
      });
  }, [employees, query, dept, sort]);

  const toggleSort = (key) => setSort((s) => ({ key, dir: s.key === key ? -s.dir : 1 }));
  const closeToast = useCallback(() => setToast(null), []);

  return (
    <div className="page">
      <div className="page-header">
        <div>
          <h2>Employees</h2>
          <p>Manage all employee records</p>
        </div>
        <button className="btn btn-primary" onClick={onAddClick}><Icon name="plus" /> Add Employee</button>
      </div>

      {error && (
        <div className="alert"><span>{error}</span><button className="btn btn-secondary" onClick={fetchEmployees}>Retry</button></div>
      )}

      <div className="card">
        <div className="toolbar">
          <div className="search">
            <Icon name="search" />
            <input type="search" placeholder="Search by name, email, department…" value={query} onChange={(e) => setQuery(e.target.value)} aria-label="Search employees" />
          </div>
          <select className="select" value={dept} onChange={(e) => setDept(e.target.value)} aria-label="Filter by department">
            <option value="">All departments</option>
            {departments.map((d) => <option key={d} value={d}>{d}</option>)}
          </select>
        </div>

        {loading ? (
          <div className="loading"><div className="spinner" /></div>
        ) : rows.length === 0 ? (
          <div className="empty-state">
            <Icon name="inbox" size={48} />
            <h4>{employees.length ? 'No matching employees' : 'No employees yet'}</h4>
            <p>{employees.length ? 'Try adjusting your search or filter.' : 'Start by adding your first employee.'}</p>
          </div>
        ) : (
          <div className="table-wrapper">
            <table>
              <thead>
                <tr>
                  {columns.map((c) => (
                    <th key={c.key} className="sortable" onClick={() => toggleSort(c.key)} aria-sort={sort.key === c.key ? (sort.dir === 1 ? 'ascending' : 'descending') : 'none'}>
                      {c.label}{sort.key === c.key ? (sort.dir === 1 ? ' ↑' : ' ↓') : ''}
                    </th>
                  ))}
                  <th style={{ textAlign: 'right' }}>Actions</th>
                </tr>
              </thead>
              <tbody>
                {rows.map((e) => (
                  <tr key={e.id}>
                    <td>
                      <div className="person">
                        <Avatar name={e.name} />
                        <div><strong>{e.name}</strong><small>{e.email}</small></div>
                      </div>
                    </td>
                    <td><span className="badge">{e.department}</span></td>
                    <td>{e.designation}</td>
                    <td>{e.age}</td>
                    <td><strong>{formatSalary(e.salary)}</strong></td>
                    <td className="actions-cell">
                      <button className="icon-btn" title="View details" aria-label={`View ${e.name}`} onClick={() => setViewing(e)}><Icon name="eye" /></button>
                      <button className="icon-btn" title="Edit" aria-label={`Edit ${e.name}`} onClick={() => onEdit(e)}><Icon name="edit" /></button>
                      <button className="icon-btn danger" title="Delete" aria-label={`Delete ${e.name}`} onClick={() => setDeleting(e)}><Icon name="trash" /></button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
        {!loading && employees.length > 0 && (
          <div className="table-footer">Showing {rows.length} of {employees.length} employees</div>
        )}
      </div>

      {viewing && (
        <Modal onClose={() => setViewing(null)} label="Employee details">
          <div className="detail-head">
            <Avatar name={viewing.name} />
            <div><h3>{viewing.name}</h3><span>{viewing.email}</span></div>
          </div>
          <dl className="detail-grid">
            <div><dt>Department</dt><dd>{viewing.department}</dd></div>
            <div><dt>Designation</dt><dd>{viewing.designation}</dd></div>
            <div><dt>Age</dt><dd>{viewing.age}</dd></div>
            <div><dt>Salary</dt><dd>{formatSalary(viewing.salary)}</dd></div>
          </dl>
          <div className="modal-actions">
            <button className="btn btn-secondary" onClick={() => setViewing(null)}>Close</button>
            <button className="btn btn-primary" onClick={() => { const e = viewing; setViewing(null); onEdit(e); }}>Edit</button>
          </div>
        </Modal>
      )}

      {deleting && (
        <Modal onClose={() => !busy && setDeleting(null)} label="Confirm delete">
          <h3>Delete employee?</h3>
          <p>Are you sure you want to delete <strong>{deleting.name}</strong>? This action cannot be undone.</p>
          <div className="modal-actions">
            <button className="btn btn-secondary" onClick={() => setDeleting(null)} disabled={busy}>Cancel</button>
            <button className="btn btn-danger" onClick={confirmDelete} disabled={busy}>{busy ? 'Deleting…' : 'Delete'}</button>
          </div>
        </Modal>
      )}

      <Toast toast={toast} onClose={closeToast} />
    </div>
  );
}

export default EmployeesList;
