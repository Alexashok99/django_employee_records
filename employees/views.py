from django.shortcuts import render, get_object_or_404
from .models import Employee

# Create your views here.
def employee_detail(request, id):
    # name = 'Bijay'
    employee = get_object_or_404(Employee, id=id)
    context = {
        'employees': employee
    }
    return render(request, 'employees_app/employee_details.html', context)