@echo off
REM Setup script for POC3 Backend Service on Windows
echo 🚀 Setting up POC3 Backend Service...

REM Check if Python 3.12 is available
python --version | findstr "3.12" >nul
if errorlevel 1 (
    echo ❌ Python 3.12 is required but not found.
    echo Please install Python 3.12 from https://python.org
    exit /b 1
)

REM Create virtual environment
echo 📦 Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo 🔓 Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo ⬆️ Upgrading pip...
pip install --upgrade pip

REM Install dependencies
echo 📚 Installing dependencies...
pip install -r backend_service\requirements.txt

REM Copy environment file
echo 🔧 Setting up environment configuration...
if not exist .env (
    copy .env.example .env
    echo ✅ Environment file created. Please edit .env with your configuration.
) else (
    echo ⚠️ Environment file already exists.
)

REM Django setup
echo 🎯 Setting up Django...
cd backend_service

REM Make migrations
echo 📋 Creating migrations...
python manage.py makemigrations

REM Apply migrations
echo 🗃️ Applying migrations...
python manage.py migrate

REM Collect static files
echo 📁 Collecting static files...
python manage.py collectstatic --noinput

REM Create superuser prompt
echo 👤 Would you like to create a superuser? (y/n)
set /p create_superuser=
if /i "%create_superuser%"=="y" (
    python manage.py createsuperuser
)

echo.
echo 🎉 Setup complete!
echo.
echo 🚀 To start the development server:
echo    cd backend_service
echo    python manage.py runserver
echo.
echo 📚 API Documentation:
echo    http://localhost:8000/api/docs/
echo.
echo 🔧 Admin Panel:
echo    http://localhost:8000/admin/
echo.

pause
