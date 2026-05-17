from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Order, OrderItem
from cart.models import Cart


class CreateOrderView(APIView):

    def post(self, request):

        user = request.user
        cart = Cart.objects.get(user=user)

        items = cart.items.all()

        if not items:
            return Response({"message": "Cart is empty"})

        order = Order.objects.create(user=user)

        total = 0

        for item in items:
            OrderItem.objects.create(
                order=order,
                product_name=item.product_name,
                price=item.price,
                quantity=item.quantity
            )
            total += item.price * item.quantity

        order.total_amount = total
        order.save()

        # clear cart after order
        cart.items.all().delete()

        return Response({
            "message": "Order created successfully",
            "order_id": order.id,
            "total": total
        })


class MyOrdersView(APIView):

    def get(self, request):

        orders = Order.objects.filter(user=request.user)

        data = []

        for order in orders:
            data.append({
                "id": order.id,
                "status": order.status,
                "total": order.total_amount,
                "items": [
                    {
                        "product_name": i.product_name,
                        "price": i.price,
                        "quantity": i.quantity
                    } for i in order.items.all()
                ]
            })

        return Response(data)