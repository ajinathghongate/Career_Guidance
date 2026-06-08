from django import forms
from .models import Expert

class ExpertForm(forms.ModelForm):
    class Meta:
        model = Expert
        fields = ['name', 'expertise_area', 'contact_info']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'expertise_area': forms.TextInput(attrs={'class': 'form-control'}),
            'contact_info': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
