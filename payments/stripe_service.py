import stripe
from django.conf import settings

stripe.api_key = "YOUR_STRIPE_SECRET_KEY"

def create_stripe_payment(amount):
    session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        line_items=[{
            'price_data': {
                'currency': 'usd',
                'product_data': {
                    'name': 'Art Purchase',
                },
                'unit_amount': int(amount * 100),
            },
            'quantity': 1,
        }],
        mode='payment',
        success_url='http://localhost:8000/payment-success/',
        cancel_url='http://localhost:8000/payment-cancel/',
    )
    return session.url