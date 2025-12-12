from django import forms  # pyright: ignore[reportMissingImports]
from .models import Applicant

class ApplicantForm(forms.ModelForm):
    class Meta:
        model = Applicant
        fields = ['full_name', 'email', 'phone', 'resume', 'experience', 'skills', 'applied_role', 'notes']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your full name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'your.email@example.com'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+94771234567'}),
            'resume': forms.FileInput(attrs={'class': 'form-control', 'accept': '.pdf'}),
            'experience': forms.NumberInput(attrs={'class': 'form-control', 'min': '0', 'step': '1'}),
            'skills': forms.Textarea(attrs={'class': 'form-control', 'rows': '3', 'placeholder': 'Python, Django, JavaScript, etc.'}),
            'applied_role': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Software Engineer'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': '4', 'placeholder': 'Any additional information you would like to share...'}),
        }

    def clean_resume(self):
        resume = self.cleaned_data.get('resume')
        if resume:
            if not resume.name.lower().endswith('.pdf'):
                raise forms.ValidationError('Please upload a PDF file.')
            if resume.size > 5 * 1024 * 1024:
                raise forms.ValidationError('Resume file too large (max 5MB).')
        return resume

