#
#
#
from django.contrib import admin

# Register your models here.
@admin.register(CarePlan)
class CarePlanAdmin(admin.ModelAdmin):

    def has_change_permission(self, request, obj=None):
        if obj and obj.is_fixed:
            return False
        return True

    def has_delete_permission(self, request, obj=None):
        return False
