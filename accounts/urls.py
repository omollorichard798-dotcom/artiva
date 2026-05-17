from django.urls import path
from .views import accounts_home

urlpatterns = [
    path('', accounts_home, name='accounts-home'),
]