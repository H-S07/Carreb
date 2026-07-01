from django.urls import path
from .views import CostEstimatorView

urlpatterns = [
    path('estimate-cost/', CostEstimatorView.as_view(), name= 'estimate-cost'),
]