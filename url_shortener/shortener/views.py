from django.shortcuts import render
from django.http import HttpResponse
from django.views import View
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import URLAddress
from.serializer import URLSerializer, CreateLinkSerializer, FullLinkSerializer
from django.utils.decorators import method_decorator

class ProcessURL(View):
    def write_url(data):
        try:     
            serializer = CreateLinkSerializer(data=data)
            if serializer.is_valid():
                serializer.save()
                return serializer
        except:
            return []

    def delete_url(url, shortCode):
        try:
            url.delete()
            return True
        except:
            return False


    def update_url(url, data):
        serializer = FullLinkSerializer(url, data = data)
        if serializer.is_valid():
            serializer.save()
            return True
        return False

    def get_url(shortCode):
        try:
            url = URLAddress.objects.get(shortCode=shortCode)
            serializer = FullLinkSerializer(url, many=False)
            return serializer.data
        except url.DoesNotExist:
            return []


    def shorten_url():
        pass

class ProcessRequest(View):
    @method_decorator(api_view(['GET', 'PUT', 'DELETE']))
    def handle_short_code_request(self, request, shortCode, format=None):
        url = ProcessURL.get_url(shortCode)
        if not url:
            return Response(status=status.HTTP_404_NOT_FOUND)
        
        if request.method == 'GET':
            return Response(url[url], status=status.HTTP_200_OK)
        if request.method == 'PUT':
            updated = ProcessURL.update_url(url, data = request.data)        
            return Response(status=status.HTTP_202_ACCEPTED) if updated else Response(status=status.HTTP_304_NOT_MODIFIED)
        if request.method == "DELETE":
            deleted = ProcessURL.delete_url(url, shortCode)
            return Response(status=status.HTTP_200_OK) if deleted else Response(status=status.HTTP_304_NOT_MODIFIED)


    @method_decorator(api_view(['POST']))
    def post(self, request, format=None):
            full_url_record = ProcessURL.write_url(request.data)
            return Response(f'Url registered {full_url_record.data}',status=status.HTTP_201_CREATED) if full_url_record else Response(status=status.HTTP_400_BAD_REQUEST)


class ProcessStatistics(View):
    def collect_statistics():
        pass

    def get_statistics():
        pass


