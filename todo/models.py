from datetime import timezone

from django.contrib.auth.models import AbstractUser
from django.db import models

from todo.utils import generate_ultra_unique_id

class User(AbstractUser):
    id = models.CharField(
        primary_key=True,
        max_length=16,
        default=generate_ultra_unique_id,
        editable=False
    )
    telegram_id = models.BigIntegerField(null=True, blank=True, unique=True)
    """
    Кастомный пользователь.
    Наследуемся от AbstractUser для совместимости с Django auth.
    Всегда есть возможность модифицировать пользователя
    """

class Category(models.Model):
    id = models.CharField(
        primary_key=True,
        max_length=16,
        default=generate_ultra_unique_id,
        editable=False
    )
    title = models.CharField(max_length=30)
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="categories"
    )

    class Meta:
        unique_together = ("title", "user")

class Task(models.Model):
    id = models.CharField(
        primary_key=True,
        max_length=16,
        default=generate_ultra_unique_id,
        editable=False
    )
    title = models.CharField(max_length=70)
    description = models.TextField(blank=True)
    due_date = models.DateTimeField()
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    categories = models.ManyToManyField(
        Category,
        related_name="tasks",
        blank=True
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="tasks"
    )
    notified_day_before = models.BooleanField(default=False)
    notified_hour_before = models.BooleanField(default=False)
    notified_now = models.BooleanField(default=False)

class TelegramLinkCode(models.Model):
    code = models.CharField(max_length=10, unique=True)
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="telegram_codes"
    )
    is_used = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)