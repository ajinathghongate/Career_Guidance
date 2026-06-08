from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from users.models import User
from tests.models import Test, Question, Result
from subscriptions.models import Plan, Subscription, Payment
from experts.models import Expert
from recommendations.models import CareerRecommendation
from tests.forms import TestForm, QuestionForm
from subscriptions.forms import PlanForm
from experts.forms import ExpertForm

def admin_required(view_func):
    """Decorator to check if user is admin"""
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated or request.user.role != User.Roles.ADMIN:
            messages.error(request, 'Access denied. Admin privileges required.')
            return redirect('home')
        return view_func(request, *args, **kwargs)
    return wrapper

@login_required
@admin_required
def admin_dashboard(request):
    context = {
        'total_users': User.objects.count(),
        'total_tests': Test.objects.count(),
        'total_plans': Plan.objects.count(),
        'total_experts': Expert.objects.count(),
        'recent_users': User.objects.order_by('-date_joined')[:5],
        'recent_results': Result.objects.order_by('-date_taken')[:5],
    }
    return render(request, 'adminpanel/admin_dashboard.html', context)

# Users Management
@login_required
@admin_required
def manage_users(request):
    users = User.objects.all().order_by('-date_joined')
    return render(request, 'adminpanel/manage_users.html', {'users': users})

@login_required
@admin_required
def edit_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    if request.method == 'POST':
        user.role = request.POST.get('role')
        user.is_active = request.POST.get('is_active') == 'on'
        user.save()
        messages.success(request, f'User {user.username} updated successfully.')
        return redirect('adminpanel:manage_users')
    return render(request, 'adminpanel/edit_user.html', {'user_obj': user})

@login_required
@admin_required
def delete_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    if request.method == 'POST':
        username = user.username
        user.delete()
        messages.success(request, f'User {username} deleted successfully.')
        return redirect('adminpanel:manage_users')
    return render(request, 'adminpanel/confirm_delete.html', {'object': user, 'type': 'User'})

# Tests Management
@login_required
@admin_required
def manage_tests(request):
    tests = Test.objects.all().order_by('-created_at')
    return render(request, 'adminpanel/manage_tests.html', {'tests': tests})

@login_required
@admin_required
def add_test(request):
    if request.method == 'POST':
        form = TestForm(request.POST)
        if form.is_valid():
            test = form.save(commit=False)
            test.created_by = request.user
            test.save()
            messages.success(request, 'Test created successfully.')
            return redirect('adminpanel:manage_tests')
    else:
        form = TestForm()
    return render(request, 'adminpanel/test_form.html', {'form': form, 'action': 'Add'})

@login_required
@admin_required
def edit_test(request, test_id):
    test = get_object_or_404(Test, id=test_id)
    if request.method == 'POST':
        form = TestForm(request.POST, instance=test)
        if form.is_valid():
            form.save()
            messages.success(request, 'Test updated successfully.')
            return redirect('adminpanel:manage_tests')
    else:
        form = TestForm(instance=test)
    return render(request, 'adminpanel/test_form.html', {'form': form, 'action': 'Edit', 'test': test})

@login_required
@admin_required
def delete_test(request, test_id):
    test = get_object_or_404(Test, id=test_id)
    if request.method == 'POST':
        test_name = test.name
        test.delete()
        messages.success(request, f'Test "{test_name}" deleted successfully.')
        return redirect('adminpanel:manage_tests')
    return render(request, 'adminpanel/confirm_delete.html', {'object': test, 'type': 'Test'})

# Questions Management
@login_required
@admin_required
def manage_questions(request):
    questions = Question.objects.all().select_related('test').order_by('-id')
    return render(request, 'adminpanel/manage_questions.html', {'questions': questions})

@login_required
@admin_required
def add_question(request):
    if request.method == 'POST':
        form = QuestionForm(request.POST)
        if form.is_valid():
            question = form.save(commit=False)
            question.source_id = request.user.id
            question.save()
            messages.success(request, 'Question added successfully.')
            return redirect('adminpanel:manage_questions')
    else:
        form = QuestionForm()
    return render(request, 'adminpanel/question_form.html', {'form': form, 'action': 'Add'})

@login_required
@admin_required
def edit_question(request, question_id):
    question = get_object_or_404(Question, id=question_id)
    if request.method == 'POST':
        form = QuestionForm(request.POST, instance=question)
        if form.is_valid():
            form.save()
            messages.success(request, 'Question updated successfully.')
            return redirect('adminpanel:manage_questions')
    else:
        form = QuestionForm(instance=question)
    return render(request, 'adminpanel/question_form.html', {'form': form, 'action': 'Edit', 'question': question})

@login_required
@admin_required
def delete_question(request, question_id):
    question = get_object_or_404(Question, id=question_id)
    if request.method == 'POST':
        question.delete()
        messages.success(request, 'Question deleted successfully.')
        return redirect('adminpanel:manage_questions')
    return render(request, 'adminpanel/confirm_delete.html', {'object': question, 'type': 'Question'})

# Plans Management
@login_required
@admin_required
def manage_plans(request):
    plans = Plan.objects.all()
    return render(request, 'adminpanel/manage_plans.html', {'plans': plans})

@login_required
@admin_required
def add_plan(request):
    if request.method == 'POST':
        form = PlanForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Plan created successfully.')
            return redirect('adminpanel:manage_plans')
    else:
        form = PlanForm()
    return render(request, 'adminpanel/plan_form.html', {'form': form, 'action': 'Add'})

@login_required
@admin_required
def edit_plan(request, plan_id):
    plan = get_object_or_404(Plan, id=plan_id)
    if request.method == 'POST':
        form = PlanForm(request.POST, instance=plan)
        if form.is_valid():
            form.save()
            messages.success(request, 'Plan updated successfully.')
            return redirect('adminpanel:manage_plans')
    else:
        form = PlanForm(instance=plan)
    return render(request, 'adminpanel/plan_form.html', {'form': form, 'action': 'Edit', 'plan': plan})

@login_required
@admin_required
def delete_plan(request, plan_id):
    plan = get_object_or_404(Plan, id=plan_id)
    if request.method == 'POST':
        plan_name = plan.name
        plan.delete()
        messages.success(request, f'Plan "{plan_name}" deleted successfully.')
        return redirect('adminpanel:manage_plans')
    return render(request, 'adminpanel/confirm_delete.html', {'object': plan, 'type': 'Plan'})

# Experts Management
@login_required
@admin_required
def manage_experts(request):
    experts = Expert.objects.all()
    return render(request, 'adminpanel/manage_experts.html', {'experts': experts})

@login_required
@admin_required
def add_expert(request):
    if request.method == 'POST':
        form = ExpertForm(request.POST)
        if form.is_valid():
            expert = form.save(commit=False)
            expert.hired_by = request.user
            expert.save()
            messages.success(request, 'Expert added successfully.')
            return redirect('adminpanel:manage_experts')
    else:
        form = ExpertForm()
    return render(request, 'adminpanel/expert_form.html', {'form': form, 'action': 'Add'})

@login_required
@admin_required
def edit_expert(request, expert_id):
    expert = get_object_or_404(Expert, id=expert_id)
    if request.method == 'POST':
        form = ExpertForm(request.POST, instance=expert)
        if form.is_valid():
            form.save()
            messages.success(request, 'Expert updated successfully.')
            return redirect('adminpanel:manage_experts')
    else:
        form = ExpertForm(instance=expert)
    return render(request, 'adminpanel/expert_form.html', {'form': form, 'action': 'Edit', 'expert': expert})

@login_required
@admin_required
def delete_expert(request, expert_id):
    expert = get_object_or_404(Expert, id=expert_id)
    if request.method == 'POST':
        expert_name = expert.name
        expert.delete()
        messages.success(request, f'Expert "{expert_name}" deleted successfully.')
        return redirect('adminpanel:manage_experts')
    return render(request, 'adminpanel/confirm_delete.html', {'object': expert, 'type': 'Expert'})
