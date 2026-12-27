from rest_framework import serializers
from .models import URLAddress


class URLSerializer(serializers.ModelSerializer):
    class Meta:
        model = URLAddress
        fields = '__all__'