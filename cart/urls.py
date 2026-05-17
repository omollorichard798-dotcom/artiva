from django.urls import path
from .views import AddToCartView, ViewCart

urlpatterns = [
    path('add/', AddToCartView.as_view()),
    path('view/', ViewCart.as_view()),
]