from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import WizardSession

class WizardInitiateView(APIView):
    def post(self, request):
        session = WizardSession.objects.create() 
        return Response({
            "session_id": session.session_id,
            "message": "Wizard session initiated"
        })

class WizardUpdateView(APIView):
    def patch(self, request, session_id):
        session = get_object_or_404(WizardSession, pk=session_id)
        data = request.data
        
        if 'has_current_car' in data:
            session.has_current_car = data['has_current_car']
        if 'current_car_details' in data:
            session.current_car_details = data['current_car_details']
        if 'preferences' in data:
            session.preferences = data['preferences']
        if 'current_step' in data:
            session.current_step = data['current_step']
            
        session.save()
        return Response({
            "message": "Progress saved",
            "current_step": session.current_step
        }, status=status.HTTP_200_OK)