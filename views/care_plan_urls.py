#
#
#
from django.urls import path
from views import care_plan

urlpatterns = [
    # 一覧
    path(
        '',
        care_plan.list_view,
        name='care_plan_list'
    ),

    # 詳細（閲覧）
    path(
        '<int:plan_id>/',
        care_plan.detail_view,
        name='care_plan_detail'
    ),

    # 確定（POST専用想定）
    path(
        '<int:plan_id>/fix/',
        care_plan.fix,
        name='care_plan_fix'
    ),

    # 確定取消（例外）
    path(
        '<int:plan_id>/cancel/',
        care_plan.cancel,
        name='care_plan_cancel'
    ),
]

