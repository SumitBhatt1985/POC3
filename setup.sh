#!/bin/bash

# Setup script for POC3 Backend Service
echo "🚀 Setting up POC3 Backend Service..."

# Check if Python 3.12 is available
if ! command -v python3.12 &> /dev/null; then
    echo "❌ Python 3.12 is required but not installed."
    exit 1
fi

# Create virtual environment
echo "📦 Creating virtual environment..."
python3.12 -m venv venv

# Activate virtual environment
echo "🔓 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "⬆️ Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "📚 Installing dependencies..."
pip install -r backend_service/requirements.txt

# Copy environment file
echo "🔧 Setting up environment configuration..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo "✅ Environment file created. Please edit .env with your configuration."
else
    echo "⚠️ Environment file already exists."
fi

# Check if PostgreSQL is running
echo "🔍 Checking PostgreSQL connection..."
if ! command -v psql &> /dev/null; then
    echo "⚠️ PostgreSQL client not found. Please ensure PostgreSQL is installed and running."
else
    echo "✅ PostgreSQL client found."
fi

# Django setup
echo "🎯 Setting up Django..."
cd backend_service

# Make migrations
echo "📋 Creating migrations..."
python manage.py makemigrations

# Apply migrations
echo "🗃️ Applying migrations..."
python manage.py migrate

# Collect static files
echo "📁 Collecting static files..."
python manage.py collectstatic --noinput

# Create superuser prompt
echo "👤 Would you like to create a superuser? (y/n)"
read -r create_superuser
if [ "$create_superuser" = "y" ]; then
    python manage.py createsuperuser
fi

echo ""
echo "🎉 Setup complete!"
echo ""
echo "🚀 To start the development server:"
echo "   cd backend_service"
echo "   python manage.py runserver"
echo ""
echo "📚 API Documentation:"
echo "   http://localhost:8000/api/docs/"
echo ""
echo "🔧 Admin Panel:"
echo "   http://localhost:8000/admin/"
echo ""
