from django.contrib import admin
from django.urls import path
from gad.views import contracts_register

urlpatterns = [
    path('admin/', admin.site.urls),
    path('gad/', contracts_register, name='contracts_register'),  # 수주관리대장
]
