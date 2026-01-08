# MySQL Database Setup for Hearth

## Step 1: Start MySQL Server

Make sure MySQL is running on your PC.

## Step 2: Create Database

Open MySQL Command Line Client or MySQL Workbench and run:

```sql
CREATE DATABASE hearth_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

## Step 3: Verify Connection

The Django settings are already configured with your credentials:
- Host: localhost
- Port: 3306
- Database: hearth_db
- Username: root
- Password: AhmadQasim4321

## Step 4: Run Migrations

After creating the database, run the following commands in the backend directory:

```bash
python manage.py makemigrations
python manage.py migrate
```

## Database Tables

The following tables will be created:

### User Management
- `auth_user` - Django's default user table
- `user_profiles` - Extended user profiles with preferences and stats
- `authtoken_token` - Authentication tokens for API access

### Recipe Management
- `recipes` - Generated and saved recipes
- `conversations` - Conversation history with prompts
- `kitchen_inventory` - User's kitchen inventory tracking

## Troubleshooting

### Connection Error
If you get a connection error, verify:
1. MySQL is running
2. Database `hearth_db` exists
3. Username `root` with password `AhmadQasim4321` has access
4. Port 3306 is not blocked

### mysqlclient Installation Issues on Windows
If `mysqlclient` fails to install, you may need:
1. Install Microsoft C++ Build Tools
2. Or use `pymysql` as an alternative (add to settings.py):
   ```python
   import pymysql
   pymysql.install_as_MySQLdb()
   ```
