# Troubleshooting Guide

## Common Issues & Solutions

### 1. "User doesn't exist" or Profile Errors

**Problem:** Created a superuser but getting profile-related errors.

**Solution:** Run the fix command:
```powershell
& "D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" "D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/backend/manage.py" create_missing_profiles
```

This creates UserProfile for any user that doesn't have one.

---

### 2. Logout Button Not Showing

**Problem:** Logged in but can't see logout button.

**Solution:** 
1. Clear browser cache and localStorage
2. Refresh the page
3. Login again

Or manually clear localStorage in browser console:
```javascript
localStorage.clear()
```

---

### 3. Profile Shows "Loading..."

**Problem:** Profile stuck on "Loading..." text.

**Solution:** 
1. Check if backend server is running
2. Check browser console for errors
3. Verify `/api/profile/` endpoint works: http://localhost:8000/api/profile/
4. Make sure you're logged in with valid token

---

### 4. Conversation History Not Updating

**Problem:** Generated recipes but history doesn't show.

**Solution:**
1. Check if conversations are being saved in database (admin panel)
2. Verify `/api/conversations/` endpoint works
3. Refresh the page to reload history

---

### 5. Can't Login with Superuser

**Problem:** Superuser credentials don't work on frontend.

**Solution:** 
Superuser accounts work the same as regular accounts. If you get errors:
1. Run `create_missing_profiles` command (see #1)
2. Try logging out and back in
3. Check if profile exists in admin panel

---

### 6. Recipe Generation Fails

**Problem:** Prompt submitted but no recipe generated.

**Solution:**
1. Check backend terminal for errors
2. Verify user profile exists (run `create_missing_profiles`)
3. Check if token is valid (logout and login again)

---

### 7. Kitchen Inventory Empty

**Problem:** Can't see kitchen inventory items.

**Solution:**
Currently inventory can only be added through:
1. Django admin panel: http://localhost:8000/admin/
2. Direct API POST to `/api/kitchen/inventory/`

Frontend UI for adding inventory items coming soon!

---

### 8. Database Connection Errors

**Problem:** Can't connect to MySQL database.

**Solution:**
1. Verify MySQL is running
2. Check database exists: `SHOW DATABASES;` should list `hearth_db`
3. Verify credentials in `backend/hearth_project/settings.py`
4. Test connection in MySQL Workbench

---

### 9. PowerShell Command Errors

**Problem:** Getting "Unexpected token" errors in PowerShell.

**Solution:**
Always use `&` operator before quoted paths:
```powershell
& "D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" manage.py runserver
```

Or switch to CMD:
```cmd
"D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" manage.py runserver
```

---

### 10. Frontend Can't Connect to Backend

**Problem:** CORS errors or "Failed to fetch" errors.

**Solution:**
1. Verify backend is running on port 8000
2. Check `API_BASE` in `js/app.js` matches your server URL
3. CORS is already configured, but verify in `settings.py`:
   - `CORS_ALLOWED_ORIGINS` includes your frontend URL
   - `django-cors-headers` is installed

---

## Quick Fixes

### Reset Everything
```powershell
# Stop server (Ctrl+C)
# Clear database
& "D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" "D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/backend/manage.py" flush

# Recreate migrations
& "D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" "D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/backend/manage.py" migrate

# Create new superuser
& "D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" "D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/backend/manage.py" createsuperuser
```

### Clear Browser Data
1. Open browser DevTools (F12)
2. Application tab → Storage → Clear site data
3. Or: `localStorage.clear()` in console

### Check What's Running
```powershell
# Check if Django is running on port 8000
netstat -ano | findstr :8000
```

---

## Useful Commands

### View All Users
```powershell
& "D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" "D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/backend/manage.py" shell
```
Then in Python shell:
```python
from django.contrib.auth.models import User
from users.models import UserProfile

# List all users
for user in User.objects.all():
    print(f"{user.username} - has profile: {hasattr(user, 'profile')}")

# Check specific user
user = User.objects.get(username='ahmad')
print(user.profile.cooking_level)
```

### Update Profile
```python
user = User.objects.get(username='ahmad')
user.profile.cooking_level = 'Expert'
user.profile.monthly_budget = 200
user.profile.save()
```
