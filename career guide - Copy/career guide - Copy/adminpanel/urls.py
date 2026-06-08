from django.urls import path
from . import views

app_name = 'adminpanel'

urlpatterns = [
    path('', views.admin_dashboard, name='dashboard'),
    
    # Users
    path('users/', views.manage_users, name='manage_users'),
    path('users/<int:user_id>/edit/', views.edit_user, name='edit_user'),
    path('users/<int:user_id>/delete/', views.delete_user, name='delete_user'),
    
    # Tests
    path('tests/', views.manage_tests, name='manage_tests'),
    path('tests/add/', views.add_test, name='add_test'),
    path('tests/<int:test_id>/edit/', views.edit_test, name='edit_test'),
    path('tests/<int:test_id>/delete/', views.delete_test, name='delete_test'),
    
    # Questions
    path('questions/', views.manage_questions, name='manage_questions'),
    path('questions/add/', views.add_question, name='add_question'),
    path('questions/<int:question_id>/edit/', views.edit_question, name='edit_question'),
    path('questions/<int:question_id>/delete/', views.delete_question, name='delete_question'),
    
    # Plans
    path('plans/', views.manage_plans, name='manage_plans'),
    path('plans/add/', views.add_plan, name='add_plan'),
    path('plans/<int:plan_id>/edit/', views.edit_plan, name='edit_plan'),
    path('plans/<int:plan_id>/delete/', views.delete_plan, name='delete_plan'),
    
    # Experts
    path('experts/', views.manage_experts, name='manage_experts'),
    path('experts/add/', views.add_expert, name='add_expert'),
    path('experts/<int:expert_id>/edit/', views.edit_expert, name='edit_expert'),
    path('experts/<int:expert_id>/delete/', views.delete_expert, name='delete_expert'),
]
