from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Payment
from .stripe_service import create_stripe_payment
from .mpesa import stk_push


class PaymentView(APIView):

    def post(self, request):

        user = request.user
        amount = request.data.get('amount')
        method = request.data.get('method')
        phone = request.data.get('phone')

        payment = Payment.objects.create(
            user=user,
            amount=amount,
            method=method
        )

        if method == 'stripe':
            url = create_stripe_payment(float(amount))
            return Response({"checkout_url": url})

        elif method == 'mpesa':
            res = stk_push(phone, amount)
            return Response(res)

        return Response({"message": "Payment initiated"})