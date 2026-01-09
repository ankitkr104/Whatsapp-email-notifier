# WhatsApp API Setup Guide

## Option 1: Whapi.Cloud (Recommended - Fastest Setup)

### Step 1: Sign Up
1. Go to https://whapi.cloud/demo
2. Click "Get Free Access"
3. Enter your email and create account
4. Verify your email

### Step 2: Get API Credentials
1. Login to your dashboard
2. Create a new instance
3. You'll get:
   - **API URL**: `https://gate.whapi.cloud/messages/text`
   - **API Token**: Your unique token (looks like: `abc123def456...`)
   - **Instance ID**: Your instance identifier

### Step 3: Connect WhatsApp
1. In dashboard, click "Connect WhatsApp"
2. Scan QR code with your WhatsApp app
3. Your WhatsApp is now connected!

### Step 4: Update config.py
```python
WHATSAPP_CONFIG = {
    'api_url': 'https://gate.whapi.cloud/messages/text',
    'phone_number': '+1234567890',  # Your WhatsApp number
    'api_key': 'your-token-here'    # Token from dashboard
}
```

### Step 5: Test Your Setup
```python
# Test message format for Whapi.Cloud
import requests

def send_test_message():
    url = "https://gate.whapi.cloud/messages/text"
    headers = {
        'Authorization': 'Bearer your-token-here',
        'Content-Type': 'application/json'
    }
    data = {
        'to': '+1234567890',  # Your number to test
        'body': 'Test message from Python!'
    }
    response = requests.post(url, json=data, headers=headers)
    print(response.json())
```

## Option 2: WASend (Alternative)

### Step 1: Sign Up
1. Go to https://wasend.dev
2. Click "Start Building Today"
3. Create account with 7-day free trial

### Step 2: Get Credentials
1. Login to dashboard
2. Go to API section
3. Copy your API key
4. Note the API endpoint

### Step 3: Update config.py
```python
WHATSAPP_CONFIG = {
    'api_url': 'https://api.wasend.dev/v1/messages',
    'phone_number': '+1234567890',
    'api_key': 'your-wasend-api-key'
}
```

## Important Notes

1. **Phone Number Format**: Always use international format (+1234567890)
2. **Free Trials**: Most services offer 5-7 day free trials
3. **Testing**: Always test with your own number first
4. **Rate Limits**: Most APIs have rate limits (e.g., 10 messages/minute)
5. **Compliance**: Only send messages to people who opted in

## Troubleshooting

### Common Issues:
- **401 Unauthorized**: Check your API key
- **400 Bad Request**: Check phone number format
- **Rate Limited**: Wait before sending more messages
- **WhatsApp Not Connected**: Re-scan QR code

### Testing Commands:
```bash
# Test your setup
python -c "from WhatsApp_Email_Notifier import *; print('Config loaded successfully')"

# Send test notification
python WhatsApp_Email_Notifier.py
```