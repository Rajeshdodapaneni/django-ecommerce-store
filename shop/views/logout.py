from django.shortcuts import render,redirect
from django.http import HttpResponse
# Create your views here.

from django.contrib.auth import logout
from django.contrib import messages   
from django.views import View


class LogoutView(View):
    def get(self,request):
        logout(request)
        messages.success(request,"You have been logged out")
        return redirect('logged_out')
