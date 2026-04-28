#!/usr/bin/env python3
"""
bot.py - WhatsApp Auto-Reply Bot using Flask webhook
This script creates a Flask server that handles incoming WhatsApp messages
and sends automated replies based on the message content.
"""

from flask import Flask, request, jsonify
from twilio.rest import Client
from config import TWILIO_SID, TWILIO_AUTH_TOKEN, TWILIO_WHATSAPP_NUMBER

# Create Flask app
app = Flask(__name__)

# Create Twilio client
client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)

def send_whatsapp_reply(to_number, message):
    """
    Send a WhatsApp reply message.

    Args:
        to_number (str): Recipient's WhatsApp number
        message (str): Reply message content

    Returns:
        str: Message SID if successful, None if failed
    """
    try:
        msg = client.messages.create(
            body=message,
            from_=f"whatsapp:{TWILIO_WHATSAPP_NUMBER}",
            to=f"whatsapp:{to_number}"
        )

        print(f"✅ Reply sent to {to_number}: {message}")
        print(f"📱 Message SID: {msg.sid}")

        return msg.sid

    except Exception as e:
        print(f"❌ Error sending reply: {e}")
        return None

def get_auto_reply(user_message):
    """
    Generate auto-reply based on user message.

    Args:
        user_message (str): Incoming message from user

    Returns:
        str: Auto-reply message
    """
    # Convert to lowercase for case-insensitive matching
    message = user_message.lower().strip()

    if message == "hi":
        return "Hello 👋 Automation ready hai!"
    elif message == "order":
        return "Apna order detail bhejein 🛒"
    else:
        return "Samajh nahi aya 😅"

@app.route("/webhook", methods=["POST"])
def webhook():
    """
    Handle incoming WhatsApp messages from Twilio webhook.
    """
    try:
        # Get message data from Twilio
        incoming_msg = request.form.get("Body", "").strip()
        user_number = request.form.get("From", "")

        if not incoming_msg or not user_number:
            return jsonify({"status": "error", "message": "Invalid request"}), 400

        print(f"📨 Incoming message from {user_number}: {incoming_msg}")

        # Generate auto-reply
        reply = get_auto_reply(incoming_msg)

        # Send reply
        sid = send_whatsapp_reply(user_number, reply)

        if sid:
            return jsonify({"status": "success", "message_sid": sid}), 200
        else:
            return jsonify({"status": "error", "message": "Failed to send reply"}), 500

    except Exception as e:
        print(f"❌ Webhook error: {e}")
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route("/", methods=["GET"])
def home():
    """
    Simple home route for testing.
    """
    return jsonify({
        "status": "running",
        "message": "WhatsApp Auto-Reply Bot is active! 🚀",
        "endpoints": {
            "webhook": "/webhook (POST)",
            "test": "/ (GET)"
        }
    })

if __name__ == "__main__":
    print("🚀 Starting WhatsApp Auto-Reply Bot...")
    print(f"📱 Twilio WhatsApp Number: {TWILIO_WHATSAPP_NUMBER}")
    print("🌐 Webhook URL: http://localhost:5000/webhook")
    print("📝 Auto-replies:")
    print("   'hi' → 'Hello 👋 Automation ready hai!'")
    print("   'order' → 'Apna order detail bhejein 🛒'")
    print("   other → 'Samajh nahi aya 😅'")
    print("\n⚠️  For production, use ngrok to expose this server!")

    # Run Flask app
    app.run(host="0.0.0.0", port=5000, debug=True)