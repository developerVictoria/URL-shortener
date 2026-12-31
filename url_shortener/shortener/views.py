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
    def write_url():
        pass

    def delete_url(shortCode):
        pass

    def update_url(shortCode):
        pass

    def get_url(shortCode):
        urls = URLAddress.objects.all()
        serializer = FullLinkSerializer(urls, many=True)
        return serializer.data
        #shorten link checked for the entrance in cache Redis
        #if not provided, search the db
        #if not present in either return empty string
        pass

    def shorten_url():
        pass

class ProcessRequest(View):
    #get the full url from the shortened one 
    @method_decorator(api_view(['GET']))
    def get(self, request, shortCode, format=None):
        urls = ProcessURL.get_url(shortCode)
        if urls:
            return Response(urls, status=status.HTTP_200_OK)
        else:
            return Response([],  status=status.HTTP_404_NOT_FOUND)


    @method_decorator(api_view(['POST']))
    def post(self, request, format=None):
        serializer = CreateLinkSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(f'Url registered {serializer.data}',status=status.HTTP_201_CREATED)
        return Response(status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, shortCode,format=None):

        return Response(f'Url deleted {shortCode}',status=status.HTTP_200_OK)

    def put(self, request, shortCode,format=None):
        return Response(f'Url deleted {shortCode}',status=status.HTTP_202_ACCEPTED)


class ProcessStatistics(View):
    def collect_statistics():
        pass

    def get_statistics():
        pass


