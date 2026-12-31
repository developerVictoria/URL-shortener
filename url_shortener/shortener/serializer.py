from rest_framework import serializers
from .models import URLAddress


class URLSerializer(serializers.ModelSerializer):
    class Meta:
        model = URLAddress
        fields = (['url', 'shortCode'])

class FullLinkSerializer(serializers.ModelSerializer):
    class Meta:
        model = URLAddress
        fields = "__all__"

class CreateLinkSerializer(serializers.ModelSerializer):
    class Meta:
        model = URLAddress
        fields = (['url'])