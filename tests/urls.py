from django.urls import path
from . import views

app_name = 'tests'

urlpatterns = [
    path('', views.tests_home, name='home'),
    path('<int:test_id>/take/', views.take_test, name='take_test'),
    path('results/', views.results_view, name='results'),
]
