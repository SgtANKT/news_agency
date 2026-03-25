from twilio.rest import Client
import dotenv

dotenv.load_dotenv()



def send_whatsapp(message):
    account_sid = dotenv.getenv("ACCOUNT_SID")
    auth_token = dotenv.getenv("AUTH_TOKEN")

    client = Client(account_sid, auth_token)

    msg = client.messages.create(
        from_=dotenv.getenv("SANDBOX_NUMBER"),  # Twilio sandbox number
        body=message,
        to=dotenv.getenv("TARGET_NUMBER")  # your number
    )

    print("[WhatsApp] Sent:", msg.sid)