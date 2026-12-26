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
    def process_request(request):
        return HttpResponse("Placeholder")

class ProcessStatistics(View):
    def collect_statistics():
        pass
    
    def get_statistics():
        pass


