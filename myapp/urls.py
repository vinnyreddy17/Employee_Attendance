from django.urls import path
from .views import login, punch_in, punch_out, attendance_report

urlpatterns = [
    path('login/',login),
    path('punch-in/',punch_in),
    path('punch-out/',punch_out),
    path('report/<int:user_id>/',attendance_report),
]