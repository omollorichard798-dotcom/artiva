from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Cart, CartItem


class AddToCartView(APIView):

    def post(self, request):
        user = request.user
        product_name = request.data.get('product_name')
        price = request.data.get('price')
        quantity = request.data.get('quantity', 1)

        cart, created = Cart.objects.get_or_create(user=user)

        item = CartItem.objects.create(
            cart=cart,
            product_name=product_name,
            price=price,
            quantity=quantity
        )

        return Response({
            "message": "Item added to cart",
            "item": product_name
        })


class ViewCart(APIView):

    def get(self, request):
        cart, created = Cart.objects.get_or_create(user=request.user)

        items = cart.items.all()

        total = sum([i.price * i.quantity for i in items])

        return Response({
            "items": [
                {
                    "product_name": i.product_name,
                    "price": i.price,
                    "quantity": i.quantity,
                    "total": i.total_price()
                } for i in items
            ],
            "cart_total": total
        })