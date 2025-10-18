from django.contrib import admin
from .models import Deal

@admin.register(Deal)
class DealAdmin(admin.ModelAdmin):
    # 리스트 컬럼
    list_display = (
        "name", "project_id", "biz_type", "client",
        "contract_date", "start_date", "end_date",
        "amount_vat_inc", "received_total", "outstanding",
        "invoice_issued", "invoice_issued_amount",
    )
    # 필터/검색/정렬
    list_filter = ("biz_type", "client", "invoice_issued", "contract_date", "start_date", "end_date")
    search_fields = ("name", "project_id", "client")
    date_hierarchy = "contract_date"
    ordering = ("-contract_date", "-id")

    # 입력 폼 구성
    fieldsets = (
        ("기본", {
            "fields": (("name", "project_id", "biz_type"), ("client",),)
        }),
        ("일정", {
            "fields": (("contract_date", "start_date", "end_date"), "stage")
        }),
        ("금액", {
            "fields": (("amount_vat_inc",),)
        }),
        ("기성(수령액)", {
            "fields": (("progress1_amount", "progress2_amount", "progress3_amount"),)
        }),
        ("세금계산서", {
            "fields": (("invoice_issued", "invoice_issued_amount"),)
        }),
               ("자동 계산(읽기전용)", {
            "fields": (("received_total", "outstanding"),)
        }),
    )

    readonly_fields = ("received_total", "outstanding")
