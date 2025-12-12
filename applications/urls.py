from django.urls import path
from . import views

app_name = 'applications'

urlpatterns = [
    path('', views.apply_view, name='apply'),
    path('thank-you/', views.thank_you, name='thank_you'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('dashboard/<int:pk>/', views.applicant_detail, name='applicant_detail'),
    path('dashboard/<int:pk>/status/', views.update_status, name='update_status'),
]

