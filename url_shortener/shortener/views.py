from django.shortcuts import render
from django.http import HttpResponse
from django.views import View
# Create your views here.

class ProcessURL(View):
    def write_url():
        pass

    def get_url():
        pass

    def shorten_url():
        pass

class ProcessRequest(View):
    #get the full url from the shortened one 
    def get(self, request, url):
        return HttpResponse(f'Url placeholder received: {url}')
    
    def post(self, request):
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


