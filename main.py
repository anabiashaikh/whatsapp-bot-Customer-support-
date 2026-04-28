# #!/usr/bin/env python3
# """
# main.py - Send WhatsApp message using Twilio API
# This script demonstrates how to send a WhatsApp message using Twilio.
# """

# from twilio.rest import Client
# from config import TWILIO_SID, TWILIO_AUTH_TOKEN, TWILIO_WHATSAPP_NUMBER

# def send_whatsapp_message(to_number, message):
#     """
#     Send a WhatsApp message using Twilio API.

#     Args:
#         to_number (str): Recipient's WhatsApp number (format: whatsapp:+1234567890)
#         message (str): Message content to send

#     Returns:
#         str: Message SID if successful, None if failed
#     """
#     try:
#         # Create Twilio client
#         client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)

#         # Send WhatsApp message
#         msg = client.messages.create(
#             body=message,
#             from_=f"whatsapp:{TWILIO_WHATSAPP_NUMBER}",
#             to=f"whatsapp:{to_number}"
#         )

#         # Print success message with SID
#         print(f"✅ WhatsApp message sent successfully!")
#         print(f"📱 Message SID: {msg.sid}")
#         print(f"📨 To: {to_number}")
#         print(f"💬 Message: {message}")

#         return msg.sid

#     except Exception as e:
#         print(f"❌ Error sending WhatsApp message: {e}")
#         return None

# if __name__ == "__main__":
#     # Example usage
#     # Replace with actual recipient number
#     recipient_number = "+1234567890"  # Format: +countrycodephonenumber
#     test_message = "Hello from WhatsApp Automation! 🚀"

#     print("📤 Sending WhatsApp message...")
#     sid = send_whatsapp_message(recipient_number, test_message)

#     if sid:
#         print(f"\n🎉 Message sent! SID: {sid}")
#     else:
#         print("\n💥 Failed to send message. Check your credentials and number format.")

#!/usr/bin/env python3

from twilio.rest import Client
from config import TWILIO_SID, TWILIO_AUTH_TOKEN, FROM_NUMBER, TO_NUMBER

def send_whatsapp_message(message):
    try:
        # Create Twilio client
        client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)

        print("📤 Sending WhatsApp message...")

        # Send message
        msg = client.messages.create(
            body=message,
            from_=FROM_NUMBER,
            to=TO_NUMBER
        )

        print("✅ WhatsApp message sent successfully!")
        print(f"📱 SID: {msg.sid}")
        print(f"📨 To: {TO_NUMBER}")
        print(f"💬 Message: {message}")

        return msg.sid

    except Exception as e:
        print(f"❌ Error sending WhatsApp message: {e}")
        return None


if __name__ == "__main__":
    test_message = "Hello 👋 WhatsApp Automation is working 🚀"

    send_whatsapp_message(test_message)