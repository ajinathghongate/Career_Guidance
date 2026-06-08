from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from tests.models import Result

@login_required
def recommendations_view(request):
    results = Result.objects.filter(user=request.user).order_by('-date_taken')
    return render(request, 'recommendations/recommendations.html', {'results': results})
