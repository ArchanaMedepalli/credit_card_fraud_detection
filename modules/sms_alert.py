import os


def send_fraud_sms(phone_number, probability):

    try:

        from twilio.rest import Client

        sid = os.getenv("TWILIO_ACCOUNT_SID")
        token = os.getenv("TWILIO_AUTH_TOKEN")
        sender = os.getenv("TWILIO_PHONE_NUMBER")

        if not all([sid, token, sender]):
            return False

        client = Client(sid, token)

        message = (
            "FRAUD ALERT: Suspicious credit card transaction "
            f"detected. Fraud probability: {probability:.2%}. "
            "Please verify the transaction."
        )

        client.messages.create(
            body=message,
            from_=sender,
            to=phone_number
        )

        return True

    except Exception as error:
        print("SMS Error:", error)
        return False
