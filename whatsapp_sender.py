import json
from twilio.rest import Client
from config import TWILIO_SID, TWILIO_AUTH_TOKEN, TWILIO_WHATSAPP_NUMBER

# Initialize Twilio client
try:
    client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)
    print("Twilio client initialized successfully")
except Exception as e:
    print(f"Warning: Twilio client initialization failed: {e}")
    client = None

# Twilio approved template SID (optional)
TEMPLATE_SID = "HXa084ad0f5d4c1d10e9e351939d69ac5c"


def send_whatsapp(to_number, message):
    """
    Send a normal WhatsApp text message via Twilio.
    """
    if not client:
        print("ERROR: Twilio client not initialized")
        return None
    
    try:
        # Clean the number - remove whatsapp: prefix if present
        clean_number = to_number.replace("whatsapp:", "").strip()
        
        msg = client.messages.create(
            body=message,
            from_=f"whatsapp:{TWILIO_WHATSAPP_NUMBER}",
            to=f"whatsapp:{clean_number}"
        )

        print(f"WhatsApp sent successfully! SID: {msg.sid}")
        return msg.sid

    except Exception as e:
        print(f"ERROR sending WhatsApp: {e}")
        return None


def send_whatsapp_template(to_number, content_variables=None):
    """
    Send a WhatsApp message using Twilio Content Template.
    """
    if not client:
        print("ERROR: Twilio client not initialized")
        return None
    
    try:
        message_data = {
            "content_sid": TEMPLATE_SID,
            "from_": f"whatsapp:{TWILIO_WHATSAPP_NUMBER}",
            "to": f"whatsapp:{to_number}"
        }

        if content_variables:
            message_data["content_variables"] = json.dumps(content_variables)

        msg = client.messages.create(**message_data)
        print(f"Template WhatsApp sent successfully! SID: {msg.sid}")
        return msg.sid

    except Exception as e:
        print(f"ERROR sending template WhatsApp: {e}")
        return None