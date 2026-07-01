# app/wizard/urls.py
from django.urls import path
from .views import WizardInitiateView, WizardUpdateView

urlpatterns = [
    path('initiate/', WizardInitiateView.as_view(), name='wizard-initiate'),
    path('update/<uuid:session_id>/', WizardUpdateView.as_view(), name='wizard-update'),
]