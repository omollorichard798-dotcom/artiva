from django.shortcuts import render
from django.http import HttpResponse


def accounts_home(request):
    return HttpResponse("Accounts App Working")