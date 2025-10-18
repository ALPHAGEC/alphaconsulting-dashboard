from django.db import models

class Deal(models.Model):
    # === 기본 정보 (라벨만 바꿔서 화면 표시명 변경) ===
    name = models.CharField("계약명", max_length=200)
    project_id = models.CharField("계약번호", max_length=50, blank=True)  # ← 기존 '프로젝트 ID'를 '계약번호'로 표시
    biz_type = models.CharField("구분", max_length=50, blank=True)
    client = models.CharField("계약자", max_length=120, blank=True)       # ← 기존 '발주처'를 '계약자'로 표시

    # === 상태/일정 ===
    stage = models.CharField("단계", max_length=20, default="계약")  # 이 대장은 계약만 볼 예정
    contract_date = models.DateField("계약일", null=True, blank=True)
    start_date    = models.DateField("착수일", null=True, blank=True)
    end_date      = models.DateField("완료일", null=True, blank=True)

    # === 금액(원) ===
    amount_vat_inc = models.DecimalField("금액(부가세포함)", max_digits=15, decimal_places=0, default=0)

    # === 기성(수령액) ===
    progress1_amount = models.DecimalField("기성 1차(수령액)", max_digits=15, decimal_places=0, default=0)
    progress2_amount = models.DecimalField("기성 2차(수령액)", max_digits=15, decimal_places=0, default=0)
    progress3_amount = models.DecimalField("기성 3차(수령액)", max_digits=15, decimal_places=0, default=0)

    # === 세금계산서 ===
    invoice_issued_amount = models.DecimalField("세금계산서 발행금액", max_digits=15, decimal_places=0, default=0)
    invoice_issued = models.BooleanField("세금계산서 발행 여부", default=False)

    # === 다음 액션 ===
    next_action = models.CharField("다음액션", max_length=200, blank=True)
    next_due    = models.DateField("다음액션 기한", null=True, blank=True)

    def __str__(self):
        return self.name

    # 파생 지표
    @property
    def received_total(self):
        return (self.progress1_amount or 0) + (self.progress2_amount or 0) + (self.progress3_amount or 0)

    @property
    def outstanding(self):
        # 미수잔액 = 계약금액 - 수령합계
        try:
            return (self.amount_vat_inc or 0) - self.received_total
        except Exception:
            return 0
