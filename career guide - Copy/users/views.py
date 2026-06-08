from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm, LoginForm
from .models import User
from tests.models import Test, Result
from recommendations.models import CareerRecommendation


def home_view(request):
    """Landing page with inline login form.
    If login is submitted, authenticate and redirect by role.
    """
    form = LoginForm(request, data=request.POST or None)
    if request.method == 'POST':
        # Authenticate manually to allow username OR email
        username_or_email = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username_or_email, password=password)
        if not user and '@' in (username_or_email or ''):
            try:
                usr = User.objects.get(email__iexact=username_or_email)
                user = authenticate(request, username=usr.username, password=password)
            except User.DoesNotExist:
                user = None
        if user:
            login(request, user)
            # Role-based redirect
            if user.role == User.Roles.ADMIN:
                return redirect('adminpanel:dashboard')
            elif user.role == User.Roles.EXPERT:
                return redirect('experts:dashboard')
            return redirect('users:dashboard')
        else:
            messages.error(request, 'Invalid credentials. Please try again.')
    return render(request, 'home.html', {'form': form})


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful.')
            return redirect('users:dashboard')
    else:
        form = RegisterForm()
    return render(request, 'users/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        username_or_email = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username_or_email, password=password)
        if not user and '@' in (username_or_email or ''):
            try:
                usr = User.objects.get(email__iexact=username_or_email)
                user = authenticate(request, username=usr.username, password=password)
            except User.DoesNotExist:
                user = None
        if user:
            login(request, user)
            # Redirect based on role
            if user.role == User.Roles.ADMIN:
                return redirect('adminpanel:dashboard')
            elif user.role == User.Roles.EXPERT:
                return redirect('experts:dashboard')
            return redirect('users:dashboard')
    else:
        form = LoginForm()
    return render(request, 'users/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('home')


@login_required
def dashboard_view(request):
    # User stats
    total_tests = Test.objects.count()
    user_results = Result.objects.filter(user=request.user).order_by('-date_taken')
    latest_result = user_results.first()
    rec_count = CareerRecommendation.objects.filter(result__user=request.user).count()

    context = {
        'total_tests': total_tests,
        'result_count': user_results.count(),
        'latest_result': latest_result,
        'recommendation_count': rec_count,
    }
    return render(request, 'users/user_dashboard.html', context)
