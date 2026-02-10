from django.db import models
from .base import SCDBaseModel

#
class Company(SCDBaseModel):
    company_code = models.CharField(max_length=20)
    name = models.CharField(max_length=255)

#
class Office(SCDBaseModel):
    company = models.ForeignKey(Company, on_delete=models.PROTECT)
    office_code = models.CharField(max_length=20)
    name = models.CharField(max_length=255)

#
class ServiceUser(SCDBaseModel):
    user_code = models.CharField(max_length=20)
    full_name = models.CharField(max_length=255)
