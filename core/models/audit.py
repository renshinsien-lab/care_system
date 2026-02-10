#
#
#
from django.db import models
from django.conf import settings
from django.utils import timezone

class AuditLog(models.Model):
    action = models.CharField(max_length=50)
    model_name = models.CharField(max_length=100)
    object_id = models.PositiveIntegerField()

    operator = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT
    )

    operated_at = models.DateTimeField(default=timezone.now)
    detail = models.TextField()
