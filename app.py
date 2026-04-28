# from flask import Flask, request, jsonify
# from rag_system import rag
# from whatsapp_sender import send_whatsapp  # function above

# app = Flask(__name__)

# @app.route("/webhook", methods=["POST"])
# def webhook():
#     print("Webhook called")  # Debug
#     # Twilio sends data as form-encoded, not JSON
#     incoming_msg = request.form.get("Body")
#     user_number = request.form.get("From")
#     print(f"Message: {incoming_msg}, From: {user_number}")  # Debug

#     if not incoming_msg or not user_number:
#         return jsonify({"status": "error", "message": "Invalid payload"}), 400

#     try:
#         answer = rag(incoming_msg)
#         send_whatsapp(user_number, answer)
#     except Exception as exc:
#         app.logger.exception("Webhook failed")
#         return jsonify({"status": "error", "message": str(exc)}), 500

#     return jsonify({"status": "success"}), 200

# if __name__ == "__main__":

#     # Run Flask on port 8000
#     app.run(host="0.0.0.0", port=8000, debug=True)

from flask import Flask, request, jsonify
from whatsapp_sender import send_whatsapp

app = Flask(__name__)

@app.route("/webhook", methods=["POST"])
def webhook():
    print("=" * 50)
    print("WEBHOOK CALLED")
    print("=" * 50)
    
    # Debug: Print all form data received
    print(f"Form data: {request.form}")
    
    # Twilio sends data as form-encoded
    incoming_msg = request.form.get("Body")
    user_number = request.form.get("From")
    
    print(f"Message: {incoming_msg}")
    print(f"From: {user_number}")
    
    if not incoming_msg or not user_number:
        print("ERROR: Missing message or sender")
        return jsonify({"status": "error", "message": "Invalid payload"}), 400

    try:
        # SIMPLE MODE - no RAG required
        answer = "Bot working hai 🚀"
        
        print(f"Sending reply to {user_number}: {answer}")
        send_whatsapp(user_number, answer)
        print("Reply sent successfully")
        
    except Exception as exc:
        print(f"ERROR: {exc}")
        return jsonify({"status": "error", "message": str(exc)}), 500

    return jsonify({"status": "success"}), 200

if __name__ == "__main__":
    # Run Flask on port 5000 as required
    print("Starting Flask server on port 5000...")
    app.run(port=5000, debug=True)