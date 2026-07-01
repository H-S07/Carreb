from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import CostEstimatorSerializer
from .services import calculate_running_cost

class CostEstimatorView(APIView):
    def post(self, request):
        serializer = CostEstimatorSerializer(data=request.data)
        if serializer.is_valid():
            result = calculate_running_cost(
                serializer.validated_data['fuel_type'],
                serializer.validated_data['annual_km']
            )
            return Response(result)
        return Response(serializer.errors, status =  400)
    
