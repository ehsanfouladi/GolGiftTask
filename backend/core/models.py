"""Abstract base models for the application."""

from __future__ import annotations

import uuid

from django.db import models
from django.utils.translation import gettext_lazy as _


class TimeStampedModel(models.Model):
    """Abstract base model with timestamp fields.

    This model adds automatic timestamp tracking to any model that inherits
    from it. It tracks when records are created and modified.

    Attributes:
        created_at (DateTimeField): Timestamp when the record was created.
        updated_at (DateTimeField): Timestamp when the record was last updated.
    """

    created_at: models.DateTimeField = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_("Created At"),
        help_text=_("Timestamp when the record was created."),
    )
    updated_at: models.DateTimeField = models.DateTimeField(
        auto_now=True,
        verbose_name=_("Updated At"),
        help_text=_("Timestamp when the record was last updated."),
    )

    class Meta:
        abstract = True
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["created_at"]),
            models.Index(fields=["updated_at"]),
        ]

    def __repr__(self) -> str:
        """String representation of the model.

        Returns:
            str: The model class name and primary key.
        """
        return f"<{self.__class__.__name__} pk={self.pk}>"


class TimeStampedUUIDModel(TimeStampedModel):
    """Abstract base model with UUID primary key and timestamps.

    This model combines UUIDs as primary keys with automatic timestamp
    tracking. It's useful for models that need globally unique identifiers
    and temporal tracking.

    Attributes:
        id (UUIDField): Primary key, auto-generated UUID.
        created_at (DateTimeField): Timestamp when the record was created.
        updated_at (DateTimeField): Timestamp when the record was last updated.
    """

    id: uuid.UUID = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
        verbose_name=_("ID"),
        help_text=_("Unique identifier for this record."),
    )

    class Meta:
        abstract = True
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["created_at"]),
            models.Index(fields=["updated_at"]),
        ]
