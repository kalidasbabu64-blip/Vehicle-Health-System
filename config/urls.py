
from django.contrib import admin
from django.urls import path, include
from accounts import views as account_views

urlpatterns = [
    path('', account_views.home_view, name='root'),

    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('vehicles/', include('vehicles.urls')),
    path('services/', include('services.urls')),
    path('reminders/', include('reminders.urls')),
]
