from django import forms
from .models import Test, Question

class TestForm(forms.ModelForm):
    class Meta:
        model = Test
        fields = ['name', 'type']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'type': forms.TextInput(attrs={'class': 'form-control'}),
        }

class QuestionForm(forms.ModelForm):
    option_a = forms.CharField(max_length=200, widget=forms.TextInput(attrs={'class': 'form-control'}))
    option_b = forms.CharField(max_length=200, widget=forms.TextInput(attrs={'class': 'form-control'}))
    option_c = forms.CharField(max_length=200, widget=forms.TextInput(attrs={'class': 'form-control'}))
    option_d = forms.CharField(max_length=200, widget=forms.TextInput(attrs={'class': 'form-control'}))
    
    class Meta:
        model = Question
        fields = ['test', 'question_text', 'correct_opt', 'source_type']
        widgets = {
            'test': forms.Select(attrs={'class': 'form-control'}),
            'question_text': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'correct_opt': forms.Select(choices=[('A', 'A'), ('B', 'B'), ('C', 'C'), ('D', 'D')], attrs={'class': 'form-control'}),
            'source_type': forms.Select(attrs={'class': 'form-control'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk and self.instance.options:
            self.fields['option_a'].initial = self.instance.options.get('A', '')
            self.fields['option_b'].initial = self.instance.options.get('B', '')
            self.fields['option_c'].initial = self.instance.options.get('C', '')
            self.fields['option_d'].initial = self.instance.options.get('D', '')
    
    def save(self, commit=True):
        instance = super().save(commit=False)
        instance.options = {
            'A': self.cleaned_data['option_a'],
            'B': self.cleaned_data['option_b'],
            'C': self.cleaned_data['option_c'],
            'D': self.cleaned_data['option_d'],
        }
        if commit:
            instance.save()
        return instance
