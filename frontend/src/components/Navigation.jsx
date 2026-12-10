import React, { useEffect, useState } from 'react';
import { employeeAPI } from '../services/api';
import { Icon } from './ui';

const items = [
  { id: 'dashboard', label: 'Dashboard', icon: 'dashboard' },
  { id: 'employees', label: 'Employees', icon: 'users' },
  { id: 'add-employee', label: 'Add Employee', icon: 'plus' },
];

function Navigation({ currentPage, onNavigate }) {
  const [open, setOpen] = useState(false);
  const [online, setOnline] = useState(null);

  useEffect(() => {
    let alive = true;
    const check = () =>
      employeeAPI.healthCheck().then(() => alive && setOnline(true)).catch(() => alive && setOnline(false));
    check();
    const t = setInterval(check, 30000);
    return () => { alive = false; clearInterval(t); };
  }, []);

  const go = (id) => { onNavigate(id); setOpen(false); };
  const active = currentPage === 'edit-employee' ? 'employees' : currentPage;

  return (
    <>
      <div className="mobile-bar">
        <button className="icon-btn" onClick={() => setOpen(true)} aria-label="Open menu"><Icon name="menu" size={22} /></button>
        Employee Management
      </div>
      {open && <div className="backdrop" onClick={() => setOpen(false)} />}
      <nav className={`sidebar ${open ? 'open' : ''}`} aria-label="Main navigation">
        <div className="brand">
          <div className="brand-logo"><Icon name="briefcase" size={22} /></div>
          <div>
            <div className="brand-title">TeamHub</div>
            <div className="brand-sub">Employee Management</div>
          </div>
        </div>
        <ul className="nav-menu">
          {items.map((it) => (
            <li key={it.id}>
              <button className={`nav-link ${active === it.id ? 'active' : ''}`} onClick={() => go(it.id)}>
                <Icon name={it.icon} />
                {it.label}
              </button>
            </li>
          ))}
        </ul>
        <div className="sidebar-footer">
          <span className={`status-dot ${online === null ? '' : online ? 'online' : 'offline'}`} />
          {online === null ? 'Checking API…' : online ? 'API connected' : 'API unreachable'}
        </div>
      </nav>
    </>
  );
}

export default Navigation;
