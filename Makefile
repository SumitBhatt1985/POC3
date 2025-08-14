# Makefile for POC3 Backend Service

.PHONY: help install setup dev test lint format clean docker-build docker-up docker-down migrate superuser

# Default target
help:
	@echo "POC3 Backend Service - Available commands:"
	@echo ""
	@echo "Setup & Installation:"
	@echo "  install     - Install dependencies"
	@echo "  setup       - Complete project setup"
	@echo ""
	@echo "Development:"
	@echo "  dev         - Run development server"
	@echo "  migrate     - Run database migrations"
	@echo "  superuser   - Create Django superuser"
	@echo ""
	@echo "Testing & Quality:"
	@echo "  test        - Run tests"
	@echo "  lint        - Run linting"
	@echo "  format      - Format code"
	@echo ""
	@echo "Docker:"
	@echo "  docker-build - Build Docker images"
	@echo "  docker-up   - Start Docker containers"
	@echo "  docker-down - Stop Docker containers"
	@echo ""
	@echo "Utilities:"
	@echo "  clean       - Clean temporary files"

# Install dependencies
install:
	pip install -r backend_service/requirements.txt

# Complete project setup
setup:
	@if [ ! -f .env ]; then cp .env.example .env; fi
	cd backend_service && python manage.py makemigrations
	cd backend_service && python manage.py migrate
	cd backend_service && python manage.py collectstatic --noinput

# Run development server
dev:
	cd backend_service && python manage.py runserver

# Run database migrations
migrate:
	cd backend_service && python manage.py makemigrations
	cd backend_service && python manage.py migrate

# Create Django superuser
superuser:
	cd backend_service && python manage.py createsuperuser

# Run tests
test:
	cd backend_service && pytest

# Run linting
lint:
	cd backend_service && flake8 .
	cd backend_service && black --check .
	cd backend_service && isort --check-only .

# Format code
format:
	cd backend_service && black .
	cd backend_service && isort .

# Docker commands
docker-build:
	docker-compose build

docker-up:
	docker-compose up -d

docker-down:
	docker-compose down

docker-logs:
	docker-compose logs -f

# Clean temporary files
clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	find . -type f -name "*.log" -delete

# Production deployment
deploy-prod:
	docker-compose -f docker-compose.yml --profile production up -d
	docker-compose exec backend python manage.py migrate
	docker-compose exec backend python manage.py collectstatic --noinput
