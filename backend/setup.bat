@echo off
REM Setup script for Hearth Django Backend

echo ========================================
echo Hearth Backend Setup
echo ========================================
echo.

REM Navigate to backend directory
cd /d "%~dp0"

echo Step 1: Checking Python virtual environment...
if not exist "..\..\.venv" (
    echo Virtual environment not found. Please create one first.
    pause
    exit /b 1
)

echo Step 2: Activating virtual environment...
call "..\..\.venv\Scripts\activate.bat"

echo Step 3: Installing dependencies...
pip install -r requirements.txt

echo.
echo Step 4: Creating MySQL database...
echo Please make sure MySQL is running!
echo.
echo Run this command in MySQL:
echo CREATE DATABASE hearth_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
echo.
pause

echo Step 5: Running Django migrations...
python manage.py makemigrations
python manage.py migrate

echo.
echo Step 6: Creating superuser (optional)...
set /p create_super="Do you want to create a superuser? (y/n): "
if /i "%create_super%"=="y" (
    python manage.py createsuperuser
)

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To start the server, run:
echo python manage.py runserver
echo.
pause
