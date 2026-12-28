from django.shortcuts import render
from django.http import HttpResponse
from django.views import View
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import URLAddress
from.serializer import URLSerializer, CreateLinkSerializer, FullLinkSerializer
from django.utils.decorators import method_decorator
# Create your views here.

class ProcessURL(View):
    def write_url():
        pass

    def get_url(shortCode):
        #shorten link checked for the entrance in cache Redis
        #if not provided, search the db
        #if not present in either return empty string
        pass

    def shorten_url():
        pass

class ProcessRequest(View):
    #get the full url from the shortened one 
    @method_decorator(api_view(['GET']))
    def get(self, request, shortCode):
        #call the get_url(url)
        #check if response if empty string - 
        #if empty return 401 Invalid request
        #if not return the proper body response:
        #{
        #"id": "1",
        #"url": "https://www.example.com/some/long/url",
        #"shortCode": "url",
        #"createdAt": "2026-12-26T12:00:00Z",
        #"updatedAt": "2026-12-26T12:00:00Z"
        #}
        #form response body nad return success
        return Response(URLSerializer({"shortCode": shortCode, "url": "https://yt.com"}).data)

    @method_decorator(api_view(['POST']))
    def post(self, request):
        serializer = CreateLinkSerializer(data=request.data)
        return HttpResponse(f'Url registered and shortened - url')

    def delete(self, request):
        pass

    def put(self, request):
        pass


class ProcessStatistics(View):
    def collect_statistics():
        pass

    def get_statistics():
        pass


