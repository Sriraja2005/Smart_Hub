from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import Certificate, StudentProfile, Project, Skill, Internship, Competition, Award
from .models import InstituteAchievement



class CertificateUploadForm(forms.ModelForm):
    class Meta:
        model = Certificate
        fields = ['title','issuer','issue_date','file','credential_url','skills_tagged']

class StudentProfileForm(forms.ModelForm):
    class Meta:
        model = StudentProfile
        exclude = ('user','created_at','updated_at','current_cgpa','attendance_pct')
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
            'blood_group': forms.Select(choices=StudentProfile._meta.get_field('blood_group').choices),
            'student_status': forms.Select(choices=StudentProfile._meta.get_field('student_status').choices),
        }

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        exclude = ('student',)

class RoleBasedLoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        input_css = 'form-control'
        self.fields['username'].widget.attrs.update({'class': input_css, 'placeholder': 'Username'})
        self.fields['password'].widget.attrs.update({'class': input_css, 'placeholder': 'Password'})


class StyledAuthenticationForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        input_css = 'form-control'
        self.fields['username'].widget.attrs.update({'class': input_css, 'placeholder': 'Username'})
        self.fields['password'].widget.attrs.update({'class': input_css, 'placeholder': 'Password'})


class SkillForm(forms.ModelForm):
    class Meta:
        model = Skill
        fields = ['name', 'proficiency', 'evidence', 'certificate']


class InternshipForm(forms.ModelForm):
    class Meta:
        model = Internship
        exclude = ('student','verified','verified_by')


class CompetitionForm(forms.ModelForm):
    class Meta:
        model = Competition
        exclude = ('student',)


class AwardForm(forms.ModelForm):
    class Meta:
        model = Award
        exclude = ('student',)

class InstituteAchievementForm(forms.ModelForm):
    class Meta:
        model = InstituteAchievement
        fields = ['title', 'description', 'date', 'category', 'photo', 'document']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Achievement title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Short description (optional)'}),
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'photo': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'document': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }