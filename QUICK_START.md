# Hearth - Quick Start Commands

## Database Setup (One-Time)

Open MySQL and run:
```sql
CREATE DATABASE hearth_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

## Backend (Django) - First Time Setup

**PowerShell:**
```powershell
cd "D:\Work\Sem 3\Artificial Intelligence\Project\ProjectSrc\backend"

& "D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" manage.py makemigrations

& "D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" manage.py migrate

& "D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" manage.py createsuperuser
```

**CMD:**
```cmd
cd "D:\Work\Sem 3\Artificial Intelligence\Project\ProjectSrc\backend"

"D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" manage.py makemigrations

"D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" manage.py migrate

"D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" manage.py createsuperuser
```

## Start Backend Server

**PowerShell:**
```powershell
cd "D:\Work\Sem 3\Artificial Intelligence\Project\ProjectSrc\backend"

& "D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" manage.py runserver
```

**CMD:**
```cmd
cd "D:\Work\Sem 3\Artificial Intelligence\Project\ProjectSrc\backend"

"D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" manage.py runserver
```

Or double-click: `backend/start.bat`

## Open Frontend

Double-click: `index.html`

Or use VS Code Live Server extension.

## Test the Application

1. Open frontend in browser
2. Register a new account
3. Try a prompt: "Quick pasta under $10"
4. View generated recipe
5. Save favorite recipes

## URLs

- Frontend: `file:///D:/Work/Sem%203/Artificial%20Intelligence/Project/ProjectSrc/index.html`
- Backend API: `http://localhost:8000/api/`
- Admin Panel: `http://localhost:8000/admin/`

## Common Tasks

### Reset Database
**PowerShell:**
```powershell
& "D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" manage.py flush
```

### Create New Migration
**PowerShell:**
```powershell
& "D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" manage.py makemigrations
& "D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" manage.py migrate
```

### View All Users (Django Shell)
**PowerShell:**
```powershell
& "D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" manage.py shell
```

Then in Python shell:
```python
from django.contrib.auth.models import User
User.objects.all()
```
