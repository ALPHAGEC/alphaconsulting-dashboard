from django.shortcuts import render
from django.contrib.auth.decorators import user_passes_test
from django.db.models import Sum, Count
from .models import Deal

# 관리자만 접근
def is_admin(user):
    return user.is_authenticated and user.username == "pnj@alphagec.com"

@user_passes_test(is_admin, login_url="/admin/login/")
def contracts_register(request):
    """
    수주관리대장: '계약' 단계만 보여주고, 년/월/기준(by)으로 필터링
    by = award(계약일) | start(착수일) | end(완료일)
    y  = 연도(예: 2025)
    m  = 월(예: 1~12)
    """
    by = request.GET.get("by", "award")  # 기본: 계약일 기준
    y = request.GET.get("y")
    m = request.GET.get("m")

    qs = Deal.objects.filter(stage="계약")

    field_map = {
        "award": "contract_date",
        "start": "start_date",
        "end":   "end_date",
    }
    date_field = field_map.get(by, "contract_date")

    if y:
        qs = qs.filter(**{f"{date_field}__year": y})
    if m:
        qs = qs.filter(**{f"{date_field}__month": m})

    qs = qs.order_by(f"-{date_field}", "-id")

    kpis = qs.aggregate(total_amount=Sum("amount_vat_inc"), count=Count("id"))

    context = {
        "deals": qs,
        "kpis": kpis,
        "by": by,
        "y": y or "",
        "m": m or "",
    }
    return render(request, "gad/contracts.html", context)
