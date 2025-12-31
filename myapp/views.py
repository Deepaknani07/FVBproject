from django.shortcuts import render, redirect
from myapp.models import Employee
from myapp.forms import EmployeeForm

# Display employees
def display(request):
    e = Employee.objects.all()
    return render(request, 'myapp/index.html', {'emp': e})

# Insert employee
def insert_view(request):
    f=EmployeeForm()
    if request.method == "POST":
        f = EmployeeForm(request.POST)
        if f.is_valid():
            f.save(commit=True)
        return redirect('/')
    
    d = {'form':f}
    return render(request,'myapp/insert.html',d)

# Update employee
def update_view(request,id):
    e = Employee.objects.get(id=id)
    if request.method=="POST":
        f = EmployeeForm(request.POST,instance=e)
        if f.is_valid():
            f.save(commit=True)
        return redirect('/')
    d = {'emp':e}
    return render(request,'myapp/update.html',d)

# Delete employee
def delete_view(request, id):
    e = Employee.objects.get(id=id)
    e.delete()
    return redirect('/')
