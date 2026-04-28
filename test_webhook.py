import requests

# Flask app ka correct URL
url = "https://congrats-dropkick-clover.ngrok-free.dev/webhook"

data = {
    "From": "whatsapp:+14155238886",  # Twilio WhatsApp sandbox number
    "Body": "What is the restaurant name?"
}

headers = {"Content-Type": "application/x-www-form-urlencoded"}

try:
    response = requests.post(url, data=data, headers=headers, timeout=10)
    print("Status Code:", response.status_code)
    try:
        print("Response JSON:", response.json())
    except ValueError:
        print("Response Text:", response.text)
except requests.exceptions.RequestException as e:
    print("Error connecting to Flask server:", e)