from core.models import TimeStampedUUIDModel
from django.db import models
from django.contrib.auth.models import (
    AbstractBaseUser,
    BaseUserManager,
    PermissionsMixin,
)


class UserManager(BaseUserManager):

    def create_user(self, email, password=None, **extra_fields):
        """Creates and saves a new user"""
        if not email:
            raise ValueError("User most have an email address")
        user = self.model(email=self.normalize_email(email), **extra_fields)
        user.set_password(password)
        user.save(using=self._db)

        return user

    def create_superuser(self, email, password):
        """Creates and saves a new superuser"""
        user = self.create_user(email, password)
        user.is_staff = True
        user.is_superuser = True
        user.save(using=self._db)
        return user


class User(AbstractBaseUser, TimeStampedUUIDModel, PermissionsMixin):
    """Custom user model that supports email instead of usernames."""

    email = models.EmailField(max_length=255, unique=True)
    first_name = models.CharField(max_length=255)
    middleName = models.CharField(max_length=255, blank=True)
    last_name = models.CharField(max_length=255)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)
    phone_number = models.CharField(max_length=20, blank=True, null=True)

    def get_full_name(self):
        return self.first_name + " " + self.last_name

    objects = UserManager()
    USERNAME_FIELD = "email"
