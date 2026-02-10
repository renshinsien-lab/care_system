#
#
#
#
from django.db import models
from .master import ServiceUser, Office

class CarePlan(models.Model):
    service_user = models.ForeignKey(ServiceUser, on_delete=models.PROTECT)
    office = models.ForeignKey(Office, on_delete=models.PROTECT)
    plan_date = models.DateField()

    is_fixed = models.BooleanField(default=False)
    fixed_at = models.DateTimeField(null=True, blank=True)

    fixed_pdf = models.FileField(
        upload_to='fixed/care_plan/',
        null=True,
        blank=True
    )
