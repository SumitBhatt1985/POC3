from django.contrib.auth.models import AbstractUser
from django.db import models
import uuid


class User(AbstractUser):
    """Custom User model with additional domain-specific fields."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    rank = models.CharField(max_length=100, help_text="User rank")
    email = models.EmailField(unique=True, help_text="User email address")
    unitname = models.CharField(max_length=100, help_text="Unit name of the user")
    mobileNo = models.CharField(max_length=20, help_text="Mobile number of the user")
    personalNo = models.CharField(max_length=20, help_text="Personal number of the user")
    designation = models.CharField(max_length=100, help_text="Designation of the user")
    phoneNo = models.CharField(max_length=20, help_text="Phone number of the user")
    status = models.BooleanField(default=True, help_text="User status (active/inactive)")

    # Keep default username auth; email uniqueness enforced separately.
    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email', 'rank', 'unitname', 'mobileNo', 'personalNo', 'designation', 'phoneNo']

    class Meta:
        db_table = 'auth_users'
        verbose_name = 'User'
        verbose_name_plural = 'Users'
        indexes = [
            models.Index(fields=['email']),
            models.Index(fields=['rank']),
            models.Index(fields=['unitname']),
        ]

    def __str__(self):
        return f"{self.username} ({self.email})"

    @property
    def is_active_status(self):
        """Return status as ACTIVE/INACTIVE string."""
        return "ACTIVE" if self.status else "INACTIVE"