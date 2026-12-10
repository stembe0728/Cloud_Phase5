# Employee Management System - React Frontend

This is a professional React frontend for the Employee Management System, built with Vite, React 18, and Axios.

## 📋 Table of Contents

- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Environment Configuration](#environment-configuration)
- [Development](#development)
- [Production Build](#production-build)
- [Deployment to Render](#deployment-to-render)
- [API Integration](#api-integration)
- [Features in Detail](#features-in-detail)
- [Troubleshooting](#troubleshooting)

## 🎯 Features

- **Dashboard**: View system statistics and employee count
- **Employee List**: Display all employees in a professional table format
- **Add Employee**: Create new employee records with validation
- **Edit Employee**: Update existing employee information
- **Delete Employee**: Remove employee records with confirmation
- **Search & Filter**: Browse and manage employees easily
- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **Error Handling**: Graceful error messages and retry functionality
- **API Integration**: Secure connection to FastAPI backend via environment variables

## 🛠️ Technology Stack

- **React 18.2**: Modern JavaScript library for UI
- **Vite**: Ultra-fast build tool and dev server
- **Axios**: HTTP client for API requests
- **CSS3**: Modern styling with responsive design
- **JavaScript (ES6+)**: Latest JavaScript features

## 📁 Project Structure

```
frontend/
├── src/
│   ├── components/
│   │   ├── Navigation.jsx           # Sidebar navigation component
│   │   └── Navigation.css           # Navigation styling
│   ├── pages/
│   │   ├── Dashboard.jsx            # Dashboard page
│   │   ├── Dashboard.css            # Dashboard styling
│   │   ├── EmployeesList.jsx        # Employee list table
│   │   ├── EmployeesList.css        # Table styling
│   │   ├── EmployeeForm.jsx         # Add/Edit employee form
│   │   └── EmployeeForm.css         # Form styling
│   ├── services/
│   │   └── api.js                   # Axios API client
│   ├── App.jsx                      # Main app component
│   ├── App.css                      # Global styles
│   └── main.jsx                     # React entry point
├── index.html                        # HTML entry point
├── vite.config.js                   # Vite configuration
├── package.json                     # Dependencies and scripts
├── .env                             # Local development (not committed)
├── .env.production                  # Production environment
├── .gitignore                       # Git ignore rules
└── README.md                        # This file
```

## 🚀 Getting Started

### Prerequisites

- Node.js (v14 or higher)
- npm or yarn package manager
- FastAPI backend running (local or remote)

### Step 1: Install Dependencies

```bash
cd frontend
npm install
```

This will install:
- React 18.2
- Vite (dev server and build tool)
- Axios (HTTP client)
- React DOM (React library for DOM)

### Step 2: Configure Environment Variables

#### For Local Development

Create a `.env` file in the `frontend/` directory:

```
VITE_API_BASE_URL=http://127.0.0.1:8000
```

This tells the app where your FastAPI backend is running. For local development, the backend should be running on your machine at port 8000.

#### For Production (Render Deployment)

The `.env.production` file is already configured:

```
VITE_API_BASE_URL=https://cloud-phase5.onrender.com
```

This points to the production backend deployed on Render.

### Step 3: Run Development Server

```bash
npm run dev
```

The app will:
- Start on `http://localhost:3000`
- Automatically open in your browser
- Support hot reload (changes refresh immediately)

### Step 4: Access the Application

Open your browser and navigate to:

```
http://localhost:3000
```

You should see the Employee Management Dashboard.

## 🔧 Environment Configuration

### Understanding Environment Variables

Environment variables are configuration values that change based on the deployment environment.

**What is `VITE_API_BASE_URL`?**
- It tells the React app where to send API requests
- In development, it points to `http://127.0.0.1:8000` (your local backend)
- In production, it points to `https://cloud-phase5.onrender.com` (Render-deployed backend)

**How does Vite use environment variables?**
- Variables must start with `VITE_` to be exposed to the client
- Access them in code with `import.meta.env.VITE_API_BASE_URL`
- Different `.env` files for different environments (dev, production)

### Setting Up Local Development

1. Ensure your FastAPI backend is running on `localhost:8000`
2. Create `.env` file with:
   ```
   VITE_API_BASE_URL=http://127.0.0.1:8000
   ```
3. Run `npm run dev`
4. Access dashboard at `http://localhost:3000`

### Setting Up Render Production

1. Backend is deployed at `https://cloud-phase5.onrender.com`
2. Use `.env.production` (already configured)
3. Build with `npm run build`
4. Deploy `dist/` folder to Render Static Site

## 💻 Development

### Available Commands

```bash
# Start development server (with hot reload)
npm run dev

# Build for production
npm run build

# Preview production build locally
npm run preview

# Install new dependencies
npm install <package-name>
```

### How the App Works

1. **Navigation**: Click menu items to navigate between pages
2. **Dashboard**: Shows total employee count and system status
3. **Employees**: View all employees in a table
4. **Add Employee**: Click "+ Add Employee" button to create new record
5. **Edit Employee**: Click "Edit" button on any employee row
6. **Delete Employee**: Click "Delete" button with confirmation

### API Integration

The frontend communicates with the backend using the API service layer:

```javascript
// File: src/services/api.js
import axios from 'axios';

const API_URL = import.meta.env.VITE_API_BASE_URL;

// Axios client configuration
const apiClient = axios.create({
  baseURL: API_URL,
  timeout: 10000, // 10 seconds
});

// Employee API methods
export const employeeAPI = {
  getAll: (skip = 0, limit = 100) => apiClient.get(`/employees?skip=${skip}&limit=${limit}`),
  getById: (id) => apiClient.get(`/employees/${id}`),
  create: (data) => apiClient.post('/employees', data),
  update: (id, data) => apiClient.put(`/employees/${id}`, data),
  delete: (id) => apiClient.delete(`/employees/${id}`),
};
```

### Form Validation

The Add/Edit Employee form validates:
- **Name**: Required, max 255 characters
- **Email**: Required, valid email format, unique
- **Age**: Required, between 18 and 100
- **Department**: Required, max 255 characters
- **Designation**: Required, max 255 characters
- **Salary**: Required, positive number

## 📦 Production Build

### Building for Production

```bash
npm run build
```

This command:
1. Minifies and optimizes all code
2. Bundles React and dependencies
3. Outputs to `dist/` folder
4. Generates HTML, CSS, and JavaScript files

The `dist/` folder contains the production-ready static files.

### Preview Production Build

Before deploying, test the production build locally:

```bash
npm run preview
```

This runs the production build on a local server for testing.

## 🌐 Deployment to Render

### Prerequisites

- Render account (free tier available)
- GitHub repository with the project

### Deployment Steps

1. **Connect to GitHub**
   - Push the entire project to a GitHub repository
   - Ensure `.gitignore` excludes `.env` and `node_modules/`

2. **Create Render Static Site**
   - Go to [Render Dashboard](https://dashboard.render.com)
   - Click "New" → "Static Site"
   - Connect to GitHub repository
   - Select the repository and branch

3. **Configure Build Settings**
   - **Root Directory**: `frontend/`
   - **Build Command**: `npm install && npm run build`
   - **Publish Directory**: `frontend/dist`

4. **Configure Environment**
   - Add environment variable in Render dashboard:
     - Key: `VITE_API_BASE_URL`
     - Value: `https://cloud-phase5.onrender.com`

5. **Deploy**
   - Click "Create Static Site"
   - Render will automatically build and deploy
   - Access your site at: `https://<your-site-name>.onrender.com`

### Environment Variables in Render

Since Vite requires build-time environment variables:
- Configure `VITE_API_BASE_URL` in Render environment settings
- Render will pass this during the build process
- The built app will use this URL for API requests

## 🔗 API Integration

### How the Frontend Talks to the Backend

1. **Request Flow**:
   ```
   React Component → Axios Client → FastAPI Backend → Database
   ```

2. **Response Flow**:
   ```
   Database → FastAPI Backend → Axios Client → React Component (State Update)
   ```

3. **Error Handling**:
   - Network errors show "Failed to load" messages
   - Backend validation errors show specific error details
   - 404 errors show "Employee not found"
   - 409 errors show "Email already exists"

### Example API Call

```javascript
// In EmployeesList.jsx
const fetchEmployees = async () => {
  try {
    setLoading(true);
    const data = await employeeAPI.getAll(0, 100);
    setEmployees(data);
  } catch (err) {
    setError('Failed to load employees');
  } finally {
    setLoading(false);
  }
};
```

## 🎨 Features in Detail

### Dashboard Page

- **Total Employees**: Shows count fetched from backend
- **System Status**: Displays backend connectivity
- **Last Updated**: Shows when data was last refreshed
- **Backend Status**: Confirms backend is reachable

### Employees List Page

- **Table Display**: Shows all employees with columns:
  - ID, Name, Email, Age, Department, Designation, Salary
- **Action Buttons**:
  - 👁️ **View**: Shows employee details in alert
  - ✏️ **Edit**: Opens edit form with prefilled data
  - 🗑️ **Delete**: Removes employee (with confirmation)
- **Notifications**: Success/error messages for all operations
- **Empty State**: Shows message when no employees exist
- **Error Handling**: Retry button if loading fails

### Add Employee Form

- **Input Fields**: Name, Email, Age, Department, Designation, Salary
- **Validation**: Real-time validation with error messages
- **Submit**: Creates employee and returns to list
- **Cancel**: Returns to employee list without saving

### Edit Employee Form

- **Prefilled Data**: Form loads with current employee data
- **Update**: Saves changes to backend
- **Cancel**: Discards changes and returns to list

### Navigation

- **Sidebar Menu**: 
  - Dashboard
  - Employees
  - Add Employee
- **Active Page Indicator**: Highlights current page
- **Responsive**: Adapts to mobile devices

## 🐛 Troubleshooting

### "Failed to load employees" Error

**Problem**: Backend connection failed

**Solutions**:
1. Check if FastAPI backend is running
2. Verify backend URL in `.env` is correct
3. Check browser console for detailed error
4. Ensure CORS is enabled on backend
5. Try the "Retry" button

### "Email already exists" Error

**Problem**: Email is not unique in database

**Solutions**:
1. Use a different email address
2. Check if employee was created before
3. Try editing instead of creating new

### "Network Error" or Timeout

**Problem**: Backend is not responding

**Solutions**:
1. Check backend server status
2. Verify internet connection
3. Check API URL in `.env`
4. Restart the backend server
5. Wait a few seconds and retry

### Form Won't Submit

**Problem**: Validation errors

**Solutions**:
1. Check for red error messages in form
2. Fix all marked fields
3. Ensure age is between 18-100
4. Ensure salary is a positive number
5. Use valid email format

### App Won't Load in Browser

**Problem**: Development server not responding

**Solutions**:
1. Verify `npm run dev` is running
2. Check if port 3000 is in use
3. Try stopping and restarting server
4. Clear browser cache and reload
5. Check terminal for error messages

### Environment Variable Not Working

**Problem**: API base URL not loading

**Solutions**:
1. Restart development server after changing `.env`
2. Variable must start with `VITE_`
3. Use `import.meta.env.VITE_API_BASE_URL` in code
4. Check file is named `.env` (not `.env.local`)
5. No quotes in `.env` values

## 📞 Support

For issues with the frontend:
1. Check browser console (F12 → Console tab)
2. Check terminal where you ran `npm run dev`
3. Verify backend is running and accessible
4. Check network tab (F12 → Network) for failed requests
5. Review this README for troubleshooting steps

## 📝 Notes

- Never commit `.env` file to Git (use `.gitignore`)
- Always use environment variables for API URLs
- Never hardcode backend credentials in code
- Test locally before deploying to Render
- Use different `.env` files for development and production
- Backend should enable CORS for frontend to work

## 🔐 Security

- API credentials are never stored in frontend code
- Backend URL is configurable via environment variables
- Passwords and secrets are never logged or displayed
- Form validation prevents invalid data submission
- Delete operations require user confirmation

---

Built with ❤️ for the Employee Management System
