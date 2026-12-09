# Getting Started Guide - Employee Management System

This guide walks you through **exactly** what to do after the project has been built.

---

## 📊 Project Status

✅ **All files created**  
✅ **Dependencies installed**  
✅ **All 21 unit tests PASSING**  
✅ **Ready for Task 1 (Local Development)**  

---

## 🎯 Quick Reference - What You Have

```
Project Location: C:\Users\stembe\OneDrive - Cisco\Desktop\Cloud_Phase5

✓ FastAPI Application (app/main.py)
✓ TiDB Cloud Configuration (app/database.py)
✓ SQLAlchemy Models (app/models.py)
✓ 7 REST API Endpoints
✓ Full CRUD Operations for Employees
✓ Automatic Swagger Documentation
✓ 21 Comprehensive Unit Tests (all passing)
✓ Render.yaml for Production Deployment
✓ Complete Documentation (README.md)
```

---

## 📋 Test Results Summary

```
============================= test session starts =============================
collected 21 items

TestHealthEndpoints (2 tests)
  ✓ test_health_check
  ✓ test_db_health_check

TestCreateEmployee (6 tests)
  ✓ test_create_employee_success
  ✓ test_create_employee_duplicate_email
  ✓ test_create_employee_invalid_email
  ✓ test_create_employee_invalid_age
  ✓ test_create_employee_invalid_salary
  ✓ test_create_employee_missing_field

TestGetEmployees (3 tests)
  ✓ test_get_all_employees_empty
  ✓ test_get_all_employees_multiple
  ✓ test_get_employees_with_pagination

TestGetEmployeeById (2 tests)
  ✓ test_get_employee_by_id_success
  ✓ test_get_employee_by_id_not_found

TestUpdateEmployee (4 tests)
  ✓ test_update_employee_full
  ✓ test_update_employee_partial
  ✓ test_update_employee_not_found
  ✓ test_update_employee_duplicate_email

TestDeleteEmployee (2 tests)
  ✓ test_delete_employee_success
  ✓ test_delete_employee_not_found

TestIntegrationScenarios (2 tests)
  ✓ test_complete_crud_workflow
  ✓ test_multiple_operations

============================== 21 passed in 1.13s ==============================
```

---

## 🚀 TASK 1: Local Development (Step-by-Step)

### Step 1: Create TiDB Cloud Starter Account & Database

**Duration: 10-15 minutes**

1. **Go to** https://tidbcloud.com
2. **Click** "Start Free" (top right)
3. **Create account** with email or GitHub
4. **Verify email**
5. **Create a TiDB Cloud Starter cluster:**
   - Click "Create Cluster"
   - Choose "Starter" (FREE)
   - Select region (e.g., `us-east-1`)
   - Cluster name: `employee-cluster` (or any name)
   - Wait 5-10 minutes for cluster to be "Available"

6. **Get Connection Credentials:**
   - Click cluster name
   - Click "Connect" button
   - You'll see connection details like:
     ```
     Host: xyz.c0bbl6p.shared.prod.aws.tidbcloud.com
     Port: 4000
     User: root
     Password: (create/copy your password)
     ```
   - **Copy these values** - you'll need them in the next step

### Step 2: Configure Environment Variables (Local)

**Duration: 2 minutes**

1. **Open PowerShell** in your project folder
2. **Copy .env.example to .env:**
   ```powershell
   cd "C:\Users\stembe\OneDrive - Cisco\Desktop\Cloud_Phase5"
   Copy-Item .env.example .env
   ```

3. **Edit .env file** with your TiDB credentials:
   - Open in Notepad or VS Code:
   ```
   TIDB_HOST=your-cluster.c0bbl6p.shared.prod.aws.tidbcloud.com
   TIDB_PORT=4000
   TIDB_USER=root
   TIDB_PASSWORD=YourActualPassword123
   TIDB_DATABASE=employee_db
   SERVER_HOST=127.0.0.1
   SERVER_PORT=8000
   ENVIRONMENT=development
   ```

   **IMPORTANT:**
   - Replace `your-cluster...` with your ACTUAL host from TiDB console
   - Replace `YourActualPassword123` with your ACTUAL password
   - DO NOT use quotes around values
   - DO NOT commit this file to GitHub

4. **Save the file** (Ctrl+S)

### Step 3: Activate Virtual Environment & Run Server

**Duration: 3 minutes**

```powershell
# 1. Navigate to project
cd "C:\Users\stembe\OneDrive - Cisco\Desktop\Cloud_Phase5"

# 2. Activate virtual environment (use the venv created earlier)
.\venv\Scripts\python.exe -m pip list
# This confirms venv is working

# 3. Start the FastAPI application
.\venv\Scripts\python.exe -m uvicorn app.main:app --reload

# You should see:
# INFO:     Uvicorn running on http://127.0.0.1:8000
# INFO:     Application startup complete
```

**KEEP THIS TERMINAL OPEN** - the server is running!

### Step 4: Test Health Checks

**Duration: 2 minutes**

**Open a NEW PowerShell window** (keep the server running in the first one)

```powershell
# Test 1: Application Health
curl http://127.0.0.1:8000/health

# Should return:
# {"status":"healthy","message":"Employee Management System is running"}

# Test 2: Database Health
curl http://127.0.0.1:8000/health/db

# Should return (if TiDB credentials are correct):
# {"connected":true,"message":"Database connection successful"}

# If you get an error, check:
# 1. TiDB host/user/password in .env file
# 2. TiDB cluster status (must be "Available")
# 3. .env file is in the right location
```

### Step 5: Access Swagger UI & Test Endpoints

**Duration: 10 minutes**

1. **Open in browser:**
   ```
   http://127.0.0.1:8000/docs
   ```

2. **You'll see interactive API documentation**

3. **Test POST /employees (Create):**
   - Click "POST /employees"
   - Click "Try it out"
   - Paste this JSON:
     ```json
     {
       "name": "John Doe",
       "email": "john@example.com",
       "age": 30,
       "department": "Engineering",
       "designation": "Senior Engineer",
       "salary": 120000.0
     }
     ```
   - Click "Execute"
   - Should return 201 with employee data

4. **Test GET /employees (List All):**
   - Click "GET /employees"
   - Click "Try it out"
   - Click "Execute"
   - Should return list with the employee you created

5. **Test GET /employees/{id} (Get One):**
   - Click "GET /employees/{id}"
   - Click "Try it out"
   - Enter `1` for id (or use the ID from create response)
   - Click "Execute"
   - Should return the employee details

6. **Test PUT /employees/{id} (Update):**
   - Click "PUT /employees/{id}"
   - Click "Try it out"
   - Enter `1` for id
   - Paste this JSON:
     ```json
     {
       "salary": 125000.0
     }
     ```
   - Click "Execute"
   - Salary should change

7. **Test DELETE /employees/{id} (Delete):**
   - Click "DELETE /employees/{id}"
   - Click "Try it out"
   - Enter `1` for id
   - Click "Execute"
   - Should return 204 (No Content)
   - Try GET /employees/1 again - should return 404

### Step 6: Verify Data in TiDB Cloud Console

**Duration: 3 minutes**

1. **Go to** https://tidbcloud.com/console
2. **Click your cluster**
3. **Click "SQL Console"** tab
4. **Run this query:**
   ```sql
   SELECT * FROM employee_db.employees;
   ```
5. **You should see:**
   - All employees you created
   - Column names: id, name, email, age, department, designation, salary, created_at, updated_at
   - Your data is stored in TiDB Cloud! ✅

### Step 7: Run Tests (Optional)

**Duration: 2 minutes**

```powershell
# Stop the server first (Ctrl+C in the first terminal)

# Run tests
.\venv\Scripts\python.exe -m pytest tests/ -v

# Should show:
# ============================== 21 passed in 1.13s ==============================
```

---

## 🌐 TASK 2: Render Deployment (Step-by-Step)

**Prerequisites: Task 1 must be working!**

### Step 1: Push Code to GitHub

**Duration: 10 minutes**

1. **Go to** https://github.com
2. **Create new repository:**
   - Name: `employee-management`
   - Description: `Employee Management REST API with FastAPI and TiDB`
   - Public or Private (your choice)
   - DO NOT initialize with README (we have one)
   - Click "Create repository"

3. **In PowerShell:**
   ```powershell
   cd "C:\Users\stembe\OneDrive - Cisco\Desktop\Cloud_Phase5"
   
   # Initialize git
   git init
   
   # Configure git (one-time)
   git config --global user.name "Your Name"
   git config --global user.email "your.email@example.com"
   
   # Add all files
   git add .
   
   # Create commit
   git commit -m "Initial commit: Employee Management System with FastAPI and TiDB"
   
   # Add remote (copy the HTTPS URL from GitHub)
   git remote add origin https://github.com/YOUR_USERNAME/employee-management.git
   
   # Push to GitHub
   git branch -M main
   git push -u origin main
   
   # You should see files appear on GitHub.com ✓
   ```

### Step 2: Connect Render to GitHub & Deploy

**Duration: 10 minutes**

1. **Go to** https://render.com
2. **Sign up** (easiest: click "Connect with GitHub")
3. **Click "New"** → **"Web Service"**
4. **Click "Connect GitHub"** and authorize
5. **Select the `employee-management` repository**
6. **Fill in deployment details:**
   - **Name:** `employee-management-api`
   - **Environment:** Python 3
   - **Build Command:**
     ```
     pip install -r requirements.txt
     ```
   - **Start Command:**
     ```
     uvicorn app.main:app --host 0.0.0.0 --port $PORT
     ```
   - **Plan:** Free (should be pre-selected)

7. **Add Environment Variables:**
   - Click "Advanced" → "Add Environment Variable"
   - Add each variable (copy from your .env file):
     ```
     TIDB_HOST = your-cluster.c0bbl6p.shared.prod.aws.tidbcloud.com
     TIDB_PORT = 4000
     TIDB_USER = root
     TIDB_PASSWORD = YourActualPassword123
     TIDB_DATABASE = employee_db
     SERVER_HOST = 0.0.0.0
     ENVIRONMENT = production
     ```
   - **DO NOT use quotes**
   - **DO NOT commit .env to GitHub** (it's in .gitignore ✓)

8. **Click "Create Web Service"**
9. **Wait 2-3 minutes** for deployment
10. **Copy your public URL** (looks like `https://employee-management-api-xxxxx.onrender.com`)

### Step 3: Test Deployed Application

**Duration: 5 minutes**

```powershell
# Replace with YOUR actual Render URL
$url = "https://employee-management-api-xxxxx.onrender.com"

# Test health
curl "$url/health"

# Test Swagger UI in browser
# https://employee-management-api-xxxxx.onrender.com/docs

# Create employee
$employee = @{
    name = "Alice Johnson"
    email = "alice@example.com"
    age = 32
    department = "Product"
    designation = "Product Lead"
    salary = 130000.0
} | ConvertTo-Json

curl -X POST "$url/employees" `
    -Headers @{"Content-Type" = "application/json"} `
    -Body $employee

# Get all employees
curl "$url/employees"

# Verify same database
# Go to TiDB Console → SQL Console
# SELECT * FROM employee_db.employees;
# Should see Alice + John from local testing
```

### Step 4: Monitor & Redeploy

**Duration: Ongoing**

**To redeploy after code changes:**

```powershell
# 1. Make changes to code
# 2. Commit
git add .
git commit -m "Update: Description of changes"

# 3. Push to GitHub
git push origin main

# 4. Render automatically rebuilds and deploys
# Check progress at https://render.com/dashboard
```

**Free Tier Notes:**
- App spins down after 15 minutes of inactivity
- First request after spin-down takes ~30 seconds
- This is normal for free tier
- No costs! 🎉

---

## 📱 API Endpoints Reference

### Health Checks
```
GET /health → Returns application status
GET /health/db → Returns database connection status
```

### Employee CRUD
```
POST   /employees              → Create new employee
GET    /employees              → Get all employees
GET    /employees/{id}         → Get one employee by ID
PUT    /employees/{id}         → Update employee
DELETE /employees/{id}         → Delete employee
```

### Interactive Testing
```
Swagger UI:  http://127.0.0.1:8000/docs
ReDoc:       http://127.0.0.1:8000/redoc
```

---

## 🔧 Troubleshooting

### "Cannot connect to TiDB"
```
✓ Check TiDB cluster status (must be "Available")
✓ Verify host/user/password in .env
✓ Make sure .env is in root folder
✓ Restart server after changing .env
```

### "Port 8000 already in use"
```powershell
# Use different port:
.\venv\Scripts\python.exe -m uvicorn app.main:app --port 8001
```

### "Module not found"
```powershell
# Reinstall dependencies:
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Tests failing
```powershell
# Tests run in-memory (not TiDB)
# They should pass without .env configured
# If failing, check test output:
.\venv\Scripts\python.exe -m pytest tests/ -v --tb=short
```

---

## 📚 File Structure

```
employee-management/
├── app/
│   ├── __init__.py              # Package
│   ├── main.py                  # FastAPI app (START HERE)
│   ├── database.py              # TiDB connection
│   ├── settings.py              # Configuration
│   ├── models.py                # Database models
│   ├── schemas.py               # Request/response schemas
│   ├── crud.py                  # Database operations
│   └── routes/
│       ├── __init__.py
│       └── employees.py         # Employee endpoints
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py              # Test setup
│   └── test_employees.py        # Test cases
│
├── .env.example                 # Example config (copy to .env)
├── .gitignore                   # Files to ignore in git
├── requirements.txt             # Dependencies
├── render.yaml                  # Render config
├── README.md                    # Full documentation
└── GETTING_STARTED.md           # This file
```

---

## 🎓 Key Concepts Reminder

**FastAPI:** Web framework for building REST APIs  
**TiDB:** Distributed MySQL-compatible database  
**SQLAlchemy:** Python tool to interact with databases  
**Render:** Free platform to deploy web applications  
**.env:** File with secrets (never commit to git)

---

## ✅ Checklist

**Task 1 - Local:**
- [ ] TiDB Cloud Starter cluster created
- [ ] .env configured with TiDB credentials
- [ ] Server running on http://127.0.0.1:8000
- [ ] Health checks pass
- [ ] Swagger UI working (/docs)
- [ ] Can create employees
- [ ] Can view employees in TiDB Console
- [ ] All 21 tests pass

**Task 2 - Render:**
- [ ] Code pushed to GitHub
- [ ] Render app created
- [ ] Environment variables set in Render
- [ ] Deployment successful
- [ ] Public URL working
- [ ] Swagger UI accessible on Render
- [ ] Can create employees on Render
- [ ] Same database shared between local & Render

---

## 🎉 Success Indicators

✅ You've successfully completed this project when:

1. **Local Application:**
   - FastAPI running on http://127.0.0.1:8000
   - Swagger UI at /docs with all endpoints
   - Can create/read/update/delete employees
   - Employees visible in TiDB Cloud Console
   - Database health check passing

2. **Render Deployment:**
   - Public URL from Render working
   - Swagger UI at `/docs` on public URL
   - Same TiDB database shared between local and Render
   - New employees created on Render visible locally

3. **Testing:**
   - All 21 tests passing
   - Code committed to GitHub

---

## 📞 Need Help?

1. **Check README.md** - Comprehensive documentation
2. **Check test files** - Examples of all API calls
3. **Review error messages** - Usually very descriptive
4. **Look at app/main.py** - Entry point of application

---

## 🚀 Next Steps After Project

1. **Add authentication** (users must log in)
2. **Add more data fields** (phone, address, etc.)
3. **Add filtering** (search employees by department)
4. **Add pagination** (limit results)
5. **Add logging** (track API calls)
6. **Connect to frontend** (React, Vue, Angular)
7. **Add data validation** (check business rules)
8. **Add caching** (improve performance)

---

**Congratulations! You have a production-ready REST API! 🎊**

Questions? Check README.md or review the code in app/main.py
