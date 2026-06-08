from django.shortcuts import render
from .models import Plan

def plans_view(request):
    plans = Plan.objects.all()
    return render(request, 'subscriptions/subscriptions.html', {'plans': plans})
