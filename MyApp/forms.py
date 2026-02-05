from django import forms

from MyApp.models import *


from django import forms
from .models import Person

class RegisterForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'סיסמה'}),
        label='סיסמה'
    )

    def clean_tz(self):
        tz = self.cleaned_data.get('tz')
        if User.objects.filter(username=tz).exists():
            raise forms.ValidationError("משתמש עם תעודת זהות זו כבר רשום במערכת.")
        return tz

    class Meta:
        model = Person
        fields = ('tz', 'first_name', 'last_name', 'age', 'salary', 'isAdmin', 'team')
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'שם פרטי'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'שם משפחה'}),
            'tz': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'תעודת זהות'}),
            'age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'גיל'}),
            'salary': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'משכורת חודשית'}),
            'isAdmin': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'team': forms.Select(attrs={'class': 'form-control'}),
        }

class TasksForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ('title', 'description', 'finalDate', 'status')
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
            'finalDate': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
        }
