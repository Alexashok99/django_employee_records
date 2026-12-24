from django.urls import path
from . import views


# Decided which url pattern to create
# Create url pattern in the main urls.py and forward it to employees.urls
# Create View in employees app
# Create the templates


urlpatterns = [

    path('<int:id>/', views.employee_detail, name='employee_details'),  # type: ignore[call-overload, arg-type]
    
]