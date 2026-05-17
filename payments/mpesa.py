import requests
import base64
from datetime import datetime

def get_access_token():
    return "YOUR_ACCESS_TOKEN"


def stk_push(phone, amount):
    url = "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest"

    headers = {
        "Authorization": f"Bearer {get_access_token()}",
        "Content-Type": "application/json"
    }

    payload = {
        "BusinessShortCode": "174379",
        "Password": "GENERATED_PASSWORD",
        "Timestamp": datetime.now().strftime("%Y%m%d%H%M%S"),
        "TransactionType": "CustomerPayBillOnline",
        "Amount": amount,
        "PartyA": phone,
        "PartyB": "174379",
        "PhoneNumber": phone,
        "CallBackURL": "https://yourdomain.com/mpesa/callback/",
        "AccountReference": "Artiva",
        "TransactionDesc": "Artwork Purchase"
    }

    response = requests.post(url, json=payload, headers=headers)
    return response.json()