# Email Configuration
# Replace with your Gmail credentials
EMAIL = "your-email@gmail.com"
PASSWORD = "your-gmail-app-password"  # Generate from Google Account Settings
IMAP_SERVER = "imap.gmail.com"

# Configuration for WhatsApp Email Notifier
EMAIL_CONFIG = {
    'imap_server': IMAP_SERVER,
    'email_address': EMAIL,
    'password': PASSWORD,
    'port': 993
}

# WhatsApp Configuration
# Replace with your WhatsApp number (include country code)
WHATSAPP_CONFIG = {
    'api_url': 'http://localhost:3001/api/sendText',
    'phone_number': '919958676923',  # Replace with YOUR WhatsApp number
    'api_key': ''  # Leave empty for local setup
}

# SETUP INSTRUCTIONS:
# 1. Copy this file to 'config.py'
# 2. Replace EMAIL with your Gmail address
# 3. Replace PASSWORD with your Gmail App Password
# 4. Replace phone_number with your WhatsApp number (with country code)
# 5. Save the file
#
# Gmail App Password Setup:
# 1. Go to https://myaccount.google.com/apppasswords
# 2. Generate a new app password
# 3. Use that password (not your regular Gmail password)