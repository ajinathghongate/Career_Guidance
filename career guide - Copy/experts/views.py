from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from users.models import User
from tests.models import Test, Question, Result
from recommendations.models import CareerRecommendation


def expert_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated or request.user.role != User.Roles.EXPERT:
            messages.error(request, 'Access denied. Expert privileges required.')
            return redirect('home')
        return view_func(request, *args, **kwargs)
    return wrapper


@login_required
@expert_required
def expert_dashboard(request):
    # Stats for expert
    total_tests = Test.objects.count()
    total_questions = Question.objects.count()
    my_questions = Question.objects.filter(source_type='EXPERT', source_id=request.user.id).count()
    results_count = Result.objects.count()
    pending_reviews = Result.objects.exclude(recommendations__generated_by_type='EXPERT').count()

    recent_results = Result.objects.order_by('-date_taken')[:6]

    context = {
        'total_tests': total_tests,
        'total_questions': total_questions,
        'my_questions': my_questions,
        'results_count': results_count,
        'pending_reviews': pending_reviews,
        'recent_results': recent_results,
    }
    return render(request, 'experts/expert_dashboard.html', context)


@login_required
@expert_required
def expert_results(request):
    # Show latest results to review with whether an expert recommendation exists
    results = (
        Result.objects
        .select_related('user', 'test')
        .order_by('-date_taken')
    )
    expert_rec_map = {
        r.id: CareerRecommendation.objects.filter(result=r, generated_by_type='EXPERT').exists()
        for r in results
    }

    return render(request, 'experts/expert_results.html', {
        'results': results,
        'expert_rec_map': expert_rec_map,
    })
