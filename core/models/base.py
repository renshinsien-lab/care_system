#
#
#
#
#

from django.db import models

class SCDBaseModel(models.Model):
    valid_from = models.DateField()
    valid_to = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        abstract = True

