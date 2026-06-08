from django.urls import path
from . import views

app_name = 'experts'

urlpatterns = [
    path('', views.expert_dashboard, name='dashboard'),
    path('results/', views.expert_results, name='results'),
]
