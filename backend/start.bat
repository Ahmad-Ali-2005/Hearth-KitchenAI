@echo off
REM Quick start script for Hearth Django Backend

cd /d "%~dp0"

echo Starting Hearth Backend Server...
echo.

call "..\..\.venv\Scripts\activate.bat"
python manage.py runserver

pause
