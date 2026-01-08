# Django Backend for Hearth Recipe App

## Setup Instructions

### 1. Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 2. Configure MySQL Database
Make sure MySQL is running on your local machine with the following credentials:
- Username: root
- Password: AhmadQasim4321
- Database: hearth_db (will be created automatically)

### 3. Create Database
Open MySQL and run:
```sql
CREATE DATABASE hearth_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 4. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser (Optional)
```bash
python manage.py createsuperuser
```

### 6. Run Development Server
```bash
python manage.py runserver
```

The API will be available at http://localhost:8000/api/

## API Endpoints

### Authentication
- POST `/api/auth/register/` - Register new user
- POST `/api/auth/login/` - Login and get token
- GET `/api/auth/verify/` - Verify token and get user data

### Profile
- GET `/api/profile/` - Get user profile
- PUT `/api/profile/` - Update user profile

### Recipes
- POST `/api/recipes/generate/` - Generate recipe from prompt
- POST `/api/recipes/save/` - Save recipe to favorites
- GET `/api/recipes/saved/` - Get saved recipes

### Conversations
- GET `/api/conversations/` - Get conversation history
- POST `/api/conversations/` - Create new conversation

### Kitchen
- GET `/api/kitchen/inventory/` - Get kitchen inventory
- POST `/api/kitchen/inventory/` - Add inventory item
- PUT `/api/kitchen/inventory/<id>/` - Update inventory item
- DELETE `/api/kitchen/inventory/<id>/` - Delete inventory item
