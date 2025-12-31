from django import forms
from myapp.models import Employee

class EmployeeForm(forms.ModelForm):
	# meta is used to declare the model
	class Meta: 
		model=Employee
		fields='__all__'