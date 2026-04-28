from twilio.rest import Client
from config import TWILIO_SID, TWILIO_AUTH_TOKEN, TWILIO_WHATSAPP_NUMBER

print(f"TWILIO_SID: {TWILIO_SID}")
print(f"TWILIO_AUTH_TOKEN: {TWILIO_AUTH_TOKEN}")
print(f"TWILIO_WHATSAPP_NUMBER: {TWILIO_WHATSAPP_NUMBER}")

try:
    client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)
    account = client.api.accounts(TWILIO_SID).fetch()
    print(f"\n✅ Account is VALID")
    print(f"Account Type: {account.type}")
    print(f"Status: {account.status}")
    print(f"Owner: {account.owner_account_sid}")
except Exception as e:
    print(f"\n❌ Account is INVALID or has issues")
    print(f"Error: {e}")
