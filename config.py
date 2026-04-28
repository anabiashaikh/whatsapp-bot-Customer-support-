# from dotenv import load_dotenv
# import os

# # Load environment variables from .env file
# load_dotenv()

# # Twilio credentials from environment variables
# TWILIO_SID = os.getenv("TWILIO_SID")
# TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
# TWILIO_WHATSAPP_NUMBER = os.getenv("TWILIO_WHATSAPP_NUMBER")

# # Validate that all required credentials are present
# if not all([TWILIO_SID, TWILIO_AUTH_TOKEN, TWILIO_WHATSAPP_NUMBER]):
#     raise ValueError("Missing required Twilio credentials in .env file")
from dotenv import load_dotenv
import os

load_dotenv()

# Twilio credentials - use fallback dummy values if not set
TWILIO_SID = os.getenv("TWILIO_SID") or "dummy_sid"
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN") or "dummy_token"
TWILIO_WHATSAPP_NUMBER = os.getenv("TWILIO_WHATSAPP_NUMBER") or "+14155238886"
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY") or ""

# Print config status (mask sensitive data)
print("=" * 50)
print("CONFIG LOADED")
print("=" * 50)
print(f"TWILIO_SID: {'*' * 10}{TWILIO_SID[-4:] if TWILIO_SID else 'NOT SET'}")
print(f"TWILIO_AUTH_TOKEN: {'*' * 10}{TWILIO_AUTH_TOKEN[-4:] if TWILIO_AUTH_TOKEN else 'NOT SET'}")
print(f"TWILIO_WHATSAPP_NUMBER: {TWILIO_WHATSAPP_NUMBER}")
print("=" * 50)