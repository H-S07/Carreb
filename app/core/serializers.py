from rest_framework import serializers

class CostEstimatorSerializer(serializers.Serializer):
    fuel_type = serializers.CharField(max_length = 20)
    annual_km = serializers.IntegerField(min_value= 0)