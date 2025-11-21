from django import forms
from .models import Student,Staff,Subject,Department

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields ='__all__'

class StaffForm(forms.ModelForm):
    class Meta:
        model = Staff
        fields = ['name', 'department', 'email']
        fields = '__all__'

class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ['name', 'code', 'department']

        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Subject Name'}),
            'code': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Subject Code'}),
            'department': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Department'}),
        }

class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department       
        fields = ['name']
        fields = '__all__'