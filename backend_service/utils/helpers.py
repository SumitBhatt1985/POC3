"""
Common utility functions for the backend service.
"""
import re
import uuid
from django.utils.text import slugify
from django.core.exceptions import ValidationError


def generate_unique_slug(model_class, title, slug_field='slug'):
    """
    Generate a unique slug for a model instance.
    
    Args:
        model_class: The Django model class
        title: The title to create slug from
        slug_field: The field name for the slug (default: 'slug')
    
    Returns:
        str: A unique slug
    """
    base_slug = slugify(title)
    slug = base_slug
    counter = 1
    
    while model_class.objects.filter(**{slug_field: slug}).exists():
        slug = f"{base_slug}-{counter}"
        counter += 1
    
    return slug


def validate_email(email):
    """
    Validate email format.
    
    Args:
        email: Email string to validate
    
    Returns:
        bool: True if valid email format
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_phone_number(phone):
    """
    Validate phone number format.
    
    Args:
        phone: Phone number string to validate
    
    Returns:
        bool: True if valid phone format
    """
    # Remove all non-digit characters
    digits_only = re.sub(r'\D', '', phone)
    
    # Check if it's between 10-15 digits
    return 10 <= len(digits_only) <= 15


def generate_sku():
    """
    Generate a unique SKU for products.
    
    Returns:
        str: A unique SKU
    """
    return f"SKU-{uuid.uuid4().hex[:8].upper()}"


def format_currency(amount, currency_symbol='$'):
    """
    Format amount as currency.
    
    Args:
        amount: The amount to format
        currency_symbol: Currency symbol (default: '$')
    
    Returns:
        str: Formatted currency string
    """
    return f"{currency_symbol}{amount:,.2f}"


def validate_password_strength(password):
    """
    Validate password strength.
    
    Args:
        password: Password string to validate
    
    Returns:
        tuple: (is_valid, errors)
    """
    errors = []
    
    if len(password) < 8:
        errors.append("Password must be at least 8 characters long.")
    
    if not re.search(r'[A-Z]', password):
        errors.append("Password must contain at least one uppercase letter.")
    
    if not re.search(r'[a-z]', password):
        errors.append("Password must contain at least one lowercase letter.")
    
    if not re.search(r'[0-9]', password):
        errors.append("Password must contain at least one digit.")
    
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        errors.append("Password must contain at least one special character.")
    
    return len(errors) == 0, errors


def sanitize_filename(filename):
    """
    Sanitize filename for safe storage.
    
    Args:
        filename: Original filename
    
    Returns:
        str: Sanitized filename
    """
    # Remove any path components
    filename = filename.split('/')[-1].split('\\')[-1]
    
    # Remove or replace invalid characters
    filename = re.sub(r'[<>:"/\\|?*]', '', filename)
    
    # Limit length
    if len(filename) > 255:
        name, ext = filename.rsplit('.', 1) if '.' in filename else (filename, '')
        max_name_length = 255 - len(ext) - 1 if ext else 255
        filename = name[:max_name_length] + ('.' + ext if ext else '')
    
    return filename


def calculate_discount_percentage(original_price, sale_price):
    """
    Calculate discount percentage.
    
    Args:
        original_price: Original price
        sale_price: Sale price
    
    Returns:
        float: Discount percentage
    """
    if original_price <= 0:
        return 0
    
    discount = original_price - sale_price
    return round((discount / original_price) * 100, 2)
