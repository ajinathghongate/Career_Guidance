from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Test, Question, Result
from recommendations.models import CareerRecommendation
import random
from django.utils import timezone
from datetime import datetime


def tests_home(request):
    tests = Test.objects.all().order_by('-created_at')
    return render(request, 'tests/test_page.html', {'tests': tests})

@login_required
def take_test(request, test_id):
    test = get_object_or_404(Test, id=test_id)
    questions = list(test.questions.all())
    
    # 10-minute timer handling
    session_key = f"test_{test.id}_start"
    start_time = request.session.get(session_key)
    if not start_time:
        start_dt = timezone.now()
        request.session[session_key] = start_dt.isoformat()
        remaining_seconds = 600
    else:
        try:
            start_dt = datetime.fromisoformat(start_time)
            if timezone.is_naive(start_dt):
                start_dt = timezone.make_aware(start_dt, timezone.get_current_timezone())
        except Exception:
            start_dt = timezone.now()
            request.session[session_key] = start_dt.isoformat()
        elapsed = (timezone.now() - start_dt).total_seconds()
        remaining_seconds = max(0, int(600 - elapsed))

    if request.method == 'POST':
        # Calculate score
        total_questions = len(questions)
        correct_answers = 0
        
        for question in questions:
            user_answer = request.POST.get(f'question_{question.id}')
            if user_answer == question.correct_opt:
                correct_answers += 1
        
        score = (correct_answers / total_questions * 100) if total_questions > 0 else 0
        incorrect_answers = max(total_questions - correct_answers, 0)
        end_dt = timezone.now()
        # Pull start from session one more time for reliability
        start_time = request.session.get(session_key)
        try:
            start_dt = datetime.fromisoformat(start_time) if start_time else end_dt
            if timezone.is_naive(start_dt):
                start_dt = timezone.make_aware(start_dt, timezone.get_current_timezone())
        except Exception:
            start_dt = end_dt
        duration_secs = int((end_dt - start_dt).total_seconds())
        
        # Create result
        result = Result.objects.create(
            user=request.user,
            test=test,
            score=score,
            analysis=(
                f"Correct: {correct_answers}, Incorrect: {incorrect_answers}, Total: {total_questions}. "
                f"You scored {score:.1f}%. Started: {start_dt.strftime('%Y-%m-%d %H:%M:%S')}, "
                f"Completed: {end_dt.strftime('%Y-%m-%d %H:%M:%S')}, Duration: {duration_secs}s."
            )
        )

        # Clear session timer
        try:
            del request.session[session_key]
        except KeyError:
            pass
        
        # Generate basic recommendation
        if score >= 80:
            career_suggestions = [
                ('Software Engineer', 'Your strong analytical skills make you ideal for software development.'),
                ('Data Scientist', 'Your problem-solving abilities align well with data science.'),
                ('Systems Architect', 'Your comprehensive understanding suits system design roles.'),
            ]
        elif score >= 60:
            career_suggestions = [
                ('Business Analyst', 'Your balanced skills fit business analysis roles.'),
                ('Project Manager', 'Your organizational skills suit project management.'),
                ('Technical Writer', 'Your communication skills align with technical writing.'),
            ]
        else:
            career_suggestions = [
                ('Customer Support', 'Your interpersonal skills are valuable in support roles.'),
                ('Sales Representative', 'Your communication abilities fit sales positions.'),
                ('Administrative Assistant', 'Your organizational skills suit administrative work.'),
            ]
        
        # Create recommendation
        suggestion = random.choice(career_suggestions)
        CareerRecommendation.objects.create(
            result=result,
            career_name=suggestion[0],
            description=suggestion[1],
            generated_by_type='SYSTEM',
            confidence_score=score
        )
        
        messages.success(request, f'Test completed! Your score: {score:.1f}%')
        return redirect('recommendations:home')
    
    return render(request, 'tests/take_test.html', {
        'test': test,
        'questions': questions,
        'remaining_seconds': remaining_seconds,
    })

@login_required
def results_view(request):
    results = Result.objects.filter(user=request.user).order_by('-date_taken')
    return render(request, 'tests/results.html', {'results': results})
