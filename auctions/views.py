from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Auction, Bid


class AuctionListView(APIView):
    def get(self, request):
        auctions = Auction.objects.filter(is_active=True)

        return Response([
            {
                "id": a.id,
                "product": a.product.title,
                "current_price": a.current_price,
                "ends_at": a.ends_at
            }
            for a in auctions
        ])


class PlaceBidView(APIView):
    def post(self, request, auction_id):
        auction = get_object_or_404(Auction, id=auction_id)

        amount = request.data.get("amount")

        if float(amount) <= float(auction.current_price):
            return Response({"error": "Bid must be higher"}, status=400)

        Bid.objects.create(
            auction=auction,
            user=request.user,
            amount=amount
        )

        auction.current_price = amount
        auction.save()

        return Response({"message": "Bid placed successfully"})