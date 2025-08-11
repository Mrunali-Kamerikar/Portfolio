# contact_form_api/urls.py
from django.urls import path
from . import views # Import views from the current app

urlpatterns = [
    path('contact/', views.ContactFormView.as_view(), name='contact_form'),
]