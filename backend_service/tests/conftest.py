"""
Test configuration for pytest-django.
"""
import pytest
from django.conf import settings
from django.test import override_settings
from rest_framework.test import APIClient
from apps.users.models import User
from apps.products.models import Category, Product


@pytest.fixture
def api_client():
    """
    Provide an API client for testing.
    """
    return APIClient()


@pytest.fixture
def user_data():
    """
    Provide sample user data for testing.
    """
    return {
        'email': 'test@example.com',
        'username': 'testuser',
        'first_name': 'Test',
        'last_name': 'User',
        'password': 'TestPassword123!'
    }


@pytest.fixture
def test_user(user_data):
    """
    Create a test user.
    """
    user = User.objects.create_user(**user_data)
    return user


@pytest.fixture
def admin_user():
    """
    Create an admin user.
    """
    return User.objects.create_superuser(
        email='admin@example.com',
        username='admin',
        password='AdminPassword123!'
    )


@pytest.fixture
def authenticated_client(api_client, test_user):
    """
    Provide an authenticated API client.
    """
    api_client.force_authenticate(user=test_user)
    return api_client


@pytest.fixture
def admin_client(api_client, admin_user):
    """
    Provide an admin API client.
    """
    api_client.force_authenticate(user=admin_user)
    return api_client


@pytest.fixture
def test_category():
    """
    Create a test category.
    """
    return Category.objects.create(
        name='Test Category',
        slug='test-category',
        description='A test category'
    )


@pytest.fixture
def test_product(test_category):
    """
    Create a test product.
    """
    return Product.objects.create(
        name='Test Product',
        slug='test-product',
        description='A test product',
        sku='TEST-001',
        price=99.99,
        category=test_category,
        stock_quantity=10
    )


@pytest.fixture
def multiple_products(test_category):
    """
    Create multiple test products.
    """
    products = []
    for i in range(5):
        product = Product.objects.create(
            name=f'Test Product {i+1}',
            slug=f'test-product-{i+1}',
            description=f'Test product {i+1} description',
            sku=f'TEST-{i+1:03d}',
            price=50.00 + (i * 10),
            category=test_category,
            stock_quantity=10 + i
        )
        products.append(product)
    return products


# Test database settings
@pytest.fixture(scope='session')
def django_db_setup():
    """
    Configure the test database.
    """
    settings.DATABASES['default'] = {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': ':memory:'
    }


# Disable logging during tests
@pytest.fixture(autouse=True)
def disable_logging():
    """
    Disable logging during tests.
    """
    import logging
    logging.disable(logging.CRITICAL)
