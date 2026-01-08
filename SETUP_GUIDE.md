# Hearth - Complete Setup Guide

## Quick Start Summary

This guide will walk you through setting up both the frontend and backend of the Hearth recipe generator application.

---

## Part 1: MySQL Database Setup

### Step 1: Start MySQL
Ensure MySQL is running on your PC.

### Step 2: Create Database
Open **MySQL Workbench** or **MySQL Command Line Client** and run:

```sql
CREATE DATABASE hearth_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Verify the database was created:
```sql
SHOW DATABASES;
```

You should see `hearth_db` in the list.

---

## Part 2: Backend Setup (Django)

### Step 1: Navigate to Backend Directory
```cmd
cd "D:\Work\Sem 3\Artificial Intelligence\Project\ProjectSrc\backend"
```

### Step 2: Activate Virtual Environment
The virtual environment is already configured at `..\..\..venv`

### Step 3: Verify Dependencies
Dependencies should already be installed. If not, run:
```cmd
pip install -r requirements.txt
```

### Step 4: Create Database Migrations
**PowerShell:**
```powershell
& "D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" manage.py makemigrations
```
**CMD:**
```cmd
"D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" manage.py makemigrations
```

### Step 5: Apply Migrations
**PowerShell:**
```powershell
& "D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" manage.py migrate
```
**CMD:**
```cmd
"D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" manage.py migrate
```

### Step 6: Create Superuser (Optional)
**PowerShell:**
```powershell
& "D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" manage.py createsuperuser
```
**CMD:**
```cmd
"D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" manage.py createsuperuser
```

### Step 7: Start Django Server
**PowerShell:**
```powershell
& "D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" manage.py runserver
```
**CMD:**
```cmd
"D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" manage.py runserver
```

The API will be available at: `http://localhost:8000/api/`

---

## Part 3: Frontend Setup

### Step 1: Open the Frontend
Simply open `index.html` in your web browser:
```
D:\Work\Sem 3\Artificial Intelligence\Project\ProjectSrc\index.html
```

Or use a local development server (recommended):
- VS Code: Right-click `index.html` → "Open with Live Server"
- Python: `python -m http.server 5500` from project root

### Step 2: First Time Access
When you open the page, you'll see a login/register modal. This is normal! The frontend requires authentication.

---

## Using the Application

### 1. Register a New Account
- Click "Register" tab in the modal
- Enter username, email, and password
- Click "Register"

### 2. Login
- Enter your username and password
- Click "Login"
- Your auth token is stored automatically

### 3. Generate Recipes
- Type a prompt in the main search bar, e.g.:
  - "Quick pasta under $10, 15 minutes"
  - "Vegetarian dinner, low effort, Italian"
  - "Use chicken and mushrooms, 30 minutes"
- Click "Generate"
- View the generated recipe in a modal

### 4. Use Quick Prompts
- Click any suggestion chip or "Use Prompt" under food cards
- It will auto-fill the prompt bar

### 5. Save Recipes
- Click "Save" on any recipe card
- Saved recipes will appear in your profile stats

### 6. Manage Kitchen Inventory
- Add items through the API or admin panel
- View expiry dates and quantities

---

## API Endpoints Reference

### Authentication
- `POST /api/auth/register/` - Register new user
- `POST /api/auth/login/` - Login and get token
- `GET /api/auth/verify/` - Verify token

### Profile
- `GET /api/profile/` - Get user profile
- `PUT /api/profile/` - Update user profile

### Recipes
- `POST /api/recipes/generate/` - Generate recipe from prompt
- `POST /api/recipes/save/` - Save recipe
- `GET /api/recipes/saved/` - Get saved recipes

### Conversations
- `GET /api/conversations/` - Get conversation history
- `POST /api/conversations/` - Create new conversation

### Kitchen Inventory
- `GET /api/kitchen/inventory/` - List inventory
- `POST /api/kitchen/inventory/` - Add inventory item
- `PUT /api/kitchen/inventory/<id>/` - Update item
- `DELETE /api/kitchen/inventory/<id>/` - Delete item

---

## Admin Panel

Access Django admin at: `http://localhost:8000/admin/`

Login with your superuser credentials to:
- Manage users
- View/edit recipes
- Manage kitchen inventory
- View conversation history

---

## Troubleshooting

### Database Connection Error
**Error:** `Unknown database 'hearth_db'`
**Solution:** Create the database in MySQL (see Part 1)

### mysqlclient Installation Error
**Error:** `error: Microsoft Visual C++ 14.0 is required`
**Solution:** 
1. Install [Microsoft C++ Build Tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/)
2. Or use PyMySQL as alternative (see DATABASE_SETUP.md)

### CORS Errors in Browser
**Error:** `Access to fetch blocked by CORS policy`
**Solution:** Make sure Django server is running and CORS is configured in settings.py (already done)

### Frontend Can't Connect
**Solution:** 
1. Verify Django server is running on port 8000
2. Check browser console for errors
3. Ensure `API_BASE` in `js/app.js` matches your server URL

### No Recipes Generated
The current implementation uses mock data. To implement real AI recipe generation:
1. Integrate with a recipe API
2. Implement ML model
3. Query your own recipe database

---

## Next Steps

### For Development
1. Add more recipe data to the database
2. Implement real recipe generation algorithm
3. Add user preferences learning
4. Implement dietary restrictions filtering
5. Add recipe rating system
6. Implement social features (sharing, comments)

### For Production
1. Change `DEBUG = False` in settings.py
2. Set a strong `SECRET_KEY`
3. Configure proper ALLOWED_HOSTS
4. Set up production database
5. Configure static file serving
6. Add HTTPS support
7. Implement proper error logging

---

## File Structure

```
ProjectSrc/
├── index.html              # Main frontend page
├── css/
│   └── styles.css          # Styles with warm color palette
├── js/
│   └── app.js              # Frontend JavaScript
├── backend/
│   ├── manage.py           # Django management script
│   ├── requirements.txt    # Python dependencies
│   ├── setup.bat          # Windows setup script
│   ├── start.bat          # Windows start script
│   ├── hearth_project/     # Django project settings
│   ├── users/              # User authentication app
│   └── recipes/            # Recipe management app
└── README.md              # Project documentation
```

---

## Support

For issues or questions:
1. Check this guide
2. Review DATABASE_SETUP.md
3. Check Django error logs
4. Check browser console for frontend errors

---

**Enjoy cooking with Hearth! 🍲**
