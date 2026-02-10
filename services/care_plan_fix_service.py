#
#
#
from django.db import transaction
from django.utils import timezone
from django.core.files.base import ContentFile

from core.models.care_plan import CarePlan
from core.models.audit import AuditLog
from pdf.render import render_care_plan_pdf

class CarePlanFixService:

    @staticmethod
    @transaction.atomic
    def fix(plan_id, operator):

        plan = CarePlan.objects.select_for_update().get(id=plan_id)

        if plan.is_fixed:
            raise ValueError("already fixed")

        pdf = render_care_plan_pdf(plan)

        plan.fixed_pdf.save(
            f'care_plan_{plan.id}.pdf',
            ContentFile(pdf),
            save=False
        )

        plan.is_fixed = True
        plan.fixed_at = timezone.now()
        plan.save()

        AuditLog.objects.create(
            action='FIX',
            model_name='CarePlan',
            object_id=plan.id,
            operator=operator,
            detail='fixed'
        )
