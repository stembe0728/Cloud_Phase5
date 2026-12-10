import React, { useState, useEffect, useMemo } from 'react';
import { employeeAPI } from '../services/api';
import { Icon, Avatar, formatSalary } from '../components/ui';

function Dashboard({ onNavigate }) {
  const [employees, setEmployees] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const load = async () => {
    try {
      setLoading(true);
      setError(null);
      setEmployees(await employeeAPI.getAll(0, 1000));
    } catch (e) {
      console.error('Error fetching stats:', e);
      setError('Failed to load dashboard data. Please check the backend connection.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { load(); }, []);

  const stats = useMemo(() => {
    const n = employees.length;
    const depts = {};
    employees.forEach((e) => { depts[e.department] = (depts[e.department] || 0) + 1; });
    const list = Object.entries(depts).sort((a, b) => b[1] - a[1]);
    return {
      n,
      payroll: employees.reduce((s, e) => s + Number(e.salary || 0), 0),
      avgAge: n ? Math.round(employees.reduce((s, e) => s + Number(e.age || 0), 0) / n) : 0,
      deptCount: list.length,
      list: list.slice(0, 6),
      recent: [...employees].sort((a, b) => b.id - a.id).slice(0, 5),
    };
  }, [employees]);

  const cards = [
    { label: 'Total Employees', value: stats.n, icon: 'users', tone: '' },
    { label: 'Departments', value: stats.deptCount, icon: 'building', tone: 'green' },
    { label: 'Annual Payroll', value: formatSalary(stats.payroll), icon: 'dollar', tone: 'amber' },
    { label: 'Average Age', value: stats.avgAge, icon: 'cake', tone: 'pink' },
  ];

  return (
    <div className="page">
      <div className="page-header">
        <div>
          <h2>Dashboard</h2>
          <p>Overview of your workforce</p>
        </div>
        <button className="btn btn-primary" onClick={() => onNavigate('add-employee')}>
          <Icon name="plus" /> Add Employee
        </button>
      </div>

      {error && (
        <div className="alert"><span>{error}</span><button className="btn btn-secondary" onClick={load}>Retry</button></div>
      )}

      {loading ? (
        <div className="loading"><div className="spinner" /></div>
      ) : (
        <>
          <div className="stats-grid">
            {cards.map((c) => (
              <div className="card stat-card" key={c.label}>
                <div className={`stat-icon ${c.tone}`}><Icon name={c.icon} size={22} /></div>
                <div>
                  <p className="stat-label">{c.label}</p>
                  <p className="stat-value">{c.value}</p>
                </div>
              </div>
            ))}
          </div>

          <div className="dash-grid">
            <div className="card card-pad">
              <h3>Headcount by department</h3>
              {stats.list.length === 0 ? (
                <p className="text-muted">No data yet.</p>
              ) : (
                stats.list.map(([name, count]) => (
                  <div className="bar-row" key={name}>
                    <span title={name}>{name}</span>
                    <div className="bar-track"><div className="bar-fill" style={{ width: `${(count / stats.list[0][1]) * 100}%` }} /></div>
                    <span className="bar-count">{count}</span>
                  </div>
                ))
              )}
            </div>

            <div className="card card-pad">
              <h3>Recently added</h3>
              {stats.recent.length === 0 ? (
                <p className="text-muted">No employees yet.</p>
              ) : (
                stats.recent.map((e) => (
                  <div className="recent-item" key={e.id}>
                    <Avatar name={e.name} />
                    <div>
                      <strong>{e.name}</strong>
                      <small>{e.designation} · {e.department}</small>
                    </div>
                  </div>
                ))
              )}
            </div>
          </div>
        </>
      )}
    </div>
  );
}

export default Dashboard;
