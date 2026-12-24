
from django.contrib import admin
from django.urls import path, include
from . import views

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path("employee/", include('employees.urls'))
    
]

# Custom 404 handler (string path mein apne app ka naam likhein)
handler404 = 'employees_main.views.custom_page_not_found'

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)
