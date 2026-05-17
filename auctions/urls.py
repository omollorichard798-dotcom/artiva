from django.urls import path
from .views import AuctionListView, PlaceBidView

urlpatterns = [
    path('', AuctionListView.as_view()),
    path('bid/<int:auction_id>/', PlaceBidView.as_view()),
]