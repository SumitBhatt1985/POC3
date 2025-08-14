# POC3 Backend Service

A comprehensive Django REST Framework-based microservice backend for the POC3 application, featuring user management, product catalog, and robust API endpoints.

## 🚀 Features

### Core Features
- **Django 5.0** with **Python 3.12**
- **Django REST Framework 3.16.x** for API development
- **PostgreSQL 18** database integration
- **Redis** for caching and session storage
- **Comprehensive User Management** with custom user model
- **Product Catalog** with categories, tags, reviews, and wishlist
- **Token-based Authentication**
- **CORS enabled** for frontend integration
- **API Documentation** with Swagger/ReDoc
- **Docker & Docker Compose** ready
- **Nginx** reverse proxy configuration
- **Testing** with pytest and factory-boy

### API Endpoints

#### Authentication & Users
- `POST /api/v1/auth/register/` - User registration
- `POST /api/v1/auth/login/` - User login
- `POST /api/v1/auth/logout/` - User logout
- `GET /api/v1/auth/profile/` - Get user profile
- `PUT /api/v1/auth/profile/` - Update user profile
- `POST /api/v1/auth/change-password/` - Change password
- `GET /api/v1/auth/users/` - List users (admin only)

#### Products
- `GET /api/v1/products/` - List products
- `POST /api/v1/products/` - Create product (admin only)
- `GET /api/v1/products/{slug}/` - Get product details
- `PUT /api/v1/products/{slug}/` - Update product (admin only)
- `DELETE /api/v1/products/{slug}/` - Delete product (admin only)
- `GET /api/v1/products/featured/` - Get featured products
- `GET /api/v1/search/` - Search products

#### Categories
- `GET /api/v1/products/categories/` - List categories
- `POST /api/v1/products/categories/` - Create category (admin only)
- `GET /api/v1/products/categories/{slug}/` - Get category details

#### Reviews & Wishlist
- `GET /api/v1/products/{slug}/reviews/` - Get product reviews
- `POST /api/v1/products/{slug}/reviews/` - Create review
- `GET /api/v1/products/wishlist/` - Get user wishlist
- `POST /api/v1/products/wishlist/` - Add to wishlist
- `DELETE /api/v1/products/wishlist/{id}/` - Remove from wishlist

#### Core
- `GET /api/v1/core/health/` - Health check
- `GET /api/v1/core/info/` - API information

#### Documentation
- `GET /api/docs/` - Swagger UI
- `GET /api/redoc/` - ReDoc
- `GET /api/schema/` - OpenAPI schema

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.12+
- PostgreSQL 18
- Redis (optional, for caching)
- Docker & Docker Compose (for containerized deployment)

### Local Development Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd POC3/backend_service
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment configuration**
   ```bash
   cp ../.env.example .env
   # Edit .env file with your configuration
   ```

5. **Database setup**
   ```bash
   # Make sure PostgreSQL is running
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

### Docker Development Setup

1. **Create environment file**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

2. **Build and run with Docker Compose**
   ```bash
   docker-compose up --build
   ```

3. **Run migrations**
   ```bash
   docker-compose exec backend python manage.py migrate
   docker-compose exec backend python manage.py createsuperuser
   ```

## 🚀 Production Deployment

### Docker Production Setup

1. **Prepare production environment**
   ```bash
   cp .env.production .env
   # Edit .env with production values
   ```

2. **Build and deploy**
   ```bash
   docker-compose -f docker-compose.yml --profile production up -d
   ```

3. **Run production setup**
   ```bash
   docker-compose exec backend python manage.py migrate
   docker-compose exec backend python manage.py collectstatic --noinput
   docker-compose exec backend python manage.py createsuperuser
   ```

## 🧪 Testing

### Run Tests
```bash
# Using pytest
pytest

# With coverage
pytest --cov=apps --cov-report=html

# Run specific test file
pytest tests/test_users.py

# Run with Docker
docker-compose exec backend pytest
```

### Test Structure
```
tests/
├── conftest.py          # Test configuration and fixtures
├── test_users.py        # User model and API tests
├── test_products.py     # Product model and API tests
├── test_core.py         # Core functionality tests
└── factories.py         # Test data factories
```

## 📁 Project Structure

```
backend_service/
├── config/                 # Django configuration
│   ├── settings.py        # Main settings
│   ├── urls.py            # URL configuration
│   ├── wsgi.py            # WSGI configuration
│   └── asgi.py            # ASGI configuration
├── apps/                   # Django applications
│   ├── core/              # Core functionality
│   ├── users/             # User management
│   └── products/          # Product catalog
├── utils/                  # Utility functions
├── tests/                  # Test files
├── static/                 # Static files
├── media/                  # Media files
├── logs/                   # Log files
├── requirements.txt        # Python dependencies
├── Dockerfile             # Docker configuration
├── pytest.ini            # Pytest configuration
└── manage.py              # Django management script
```

## 🔧 Configuration

### Environment Variables

Key environment variables for configuration:

```env
# Django Settings
DEBUG=True/False
SECRET_KEY=your-secret-key
ALLOWED_HOSTS=localhost,127.0.0.1

# Database
DB_NAME=backend_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432

# Redis
REDIS_URL=redis://localhost:6379/0

# CORS
CORS_ALLOW_ALL_ORIGINS=True/False
```

### Database Configuration

The backend uses PostgreSQL with the following models:
- **User** - Custom user model with extended fields
- **UserProfile** - Additional user information
- **Category** - Product categorization
- **Product** - Main product model
- **ProductImage** - Product images
- **Tag** - Product tagging
- **Review** - Product reviews
- **Wishlist** - User wishlists

## 🔒 Security Features

- Token-based authentication
- CORS configuration for frontend integration
- Rate limiting with Nginx
- Input validation and sanitization
- SQL injection protection
- XSS protection headers
- CSRF protection
- HTTPS enforcement in production

## 📊 Monitoring & Logging

- Structured logging with different levels
- Health check endpoints
- Error tracking integration ready
- Performance monitoring ready
- Database query optimization

## 🚀 Scaling Considerations

The backend is designed for microservices architecture:
- Stateless design for horizontal scaling
- Redis for shared caching
- Database connection pooling
- Async task support with Celery
- Load balancer ready
- Container orchestration ready

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Write tests for new functionality
5. Ensure all tests pass
6. Submit a pull request

## 📝 API Documentation

Once the server is running, you can access:
- **Swagger UI**: http://localhost:8000/api/docs/
- **ReDoc**: http://localhost:8000/api/redoc/
- **OpenAPI Schema**: http://localhost:8000/api/schema/

## 🔧 Development Commands

```bash
# Database operations
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser

# Static files
python manage.py collectstatic

# Create sample data
python manage.py shell
# Use the shell to create test data

# Run development server
python manage.py runserver

# Run tests
pytest

# Code formatting
black .
isort .
flake8 .
```

## 📞 Support

For support and questions:
- Check the API documentation at `/api/docs/`
- Review the code comments and docstrings
- Check the test files for usage examples

## 📄 License

This project is proprietary software. All rights reserved.
#   P O C 3  
 