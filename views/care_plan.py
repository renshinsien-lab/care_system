#
#
#
from django.shortcuts import redirect
from services.care_plan_fix_service import CarePlanFixService

def fix(request, plan_id):
    CarePlanFixService.fix(plan_id, request.user)
    return redirect('care_plan_detail', plan_id=plan_id)


from django.shortcuts import render, redirect
from core.models.care_plan import CarePlan
from services.care_plan_fix_service import CarePlanFixService
from services.care_plan_cancel_service import CarePlanCancelService

def list_view(request):
    plans = CarePlan.objects.all()
    return render(request, 'care_plan/list.html', {
        'plans': plans
    })

def list_view(request):
    plans = CarePlan.objects.all()
    return render(request, 'care_plan/list.html', {
        'plans': plans
    })

def detail_view(request, plan_id):
    plan = CarePlan.objects.get(id=plan_id)
    return render(request, 'care_plan/detail.html', {
        'plan': plan
    })

def fix(request, plan_id):
    if request.method == 'POST':
        CarePlanFixService.fix(
            plan_id=plan_id,
            operator=request.user
        )
    return redirect('care_plan_detail', plan_id=plan_id)

def cancel(request, plan_id):
    if request.method == 'POST':
        CarePlanCancelService.cancel(
            plan_id=plan_id,
            operator=request.user,
            reason=request.POST.get('reason')
        )
    return redirect('care_plan_detail', plan_id=plan_id)
