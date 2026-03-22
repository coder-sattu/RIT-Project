from twilio.rest import Client
from sms_config import TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_PHONE_NUMBER, YOUR_PHONE_NUMBER, SMS_ENABLED

def send_sms():
    """Send SMS alert if SMS is enabled and configured"""
    
    # Check if SMS is disabled
    if not SMS_ENABLED:
        print("SMS alerts are disabled")
        return
    
    # Check if credentials are configured
    if TWILIO_ACCOUNT_SID == "YOUR_TWILIO_ACCOUNT_SID" or TWILIO_AUTH_TOKEN == "YOUR_TWILIO_AUTH_TOKEN":
        print("SMS credentials not configured. Please update sms_config.py")
        return
    
    try:
        client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
        
        message = client.messages.create(
            body="⚠ Garbage detected on the street by Smart Garbage Monitoring System.",
            from_=TWILIO_PHONE_NUMBER,
            to=YOUR_PHONE_NUMBER
        )
        
        print("SMS Sent:", message.sid)
        
    except Exception as e:
        print(f"SMS sending failed: {e}")
        raise e