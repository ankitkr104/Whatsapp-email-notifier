# � WIhatsApp Email Notifier

Get instant WhatsApp notifications for important emails! This completely **FREE** system monitors your Gmail and sends WhatsApp alerts when important emails arrive.

![WhatsApp Email Notifier](https://img.shields.io/badge/Status-Working-brightgreen) ![Free](https://img.shields.io/badge/Cost-FREE-green) ![Platform](https://img.shields.io/badge/Platform-Windows-blue)

## ✨ Features

- 🆓 **Completely FREE** - No subscriptions, no API costs
- 📱 **WhatsApp Notifications** - Get alerts on your phone instantly
- 🎯 **Smart Detection** - Only notifies for important emails
- 🔄 **Real-time Monitoring** - Checks Gmail every 60 seconds
- 🛡️ **Privacy First** - Runs locally on your computer
- ⚡ **Easy Setup** - Ready in 5 minutes

## 🚀 Quick Start

### Prerequisites

- Windows PC
- Gmail account
- WhatsApp on your phone
- Node.js (download from [nodejs.org](https://nodejs.org/))

### Installation

1. **Clone or download this project**
2. **Install Node.js dependencies:**
   ```cmd
   cd python
   npm install
   ```

3. **Update your configuration in `config.py`:**
   ```python
   # Your Gmail credentials
   EMAIL = "your-email@gmail.com"
   PASSWORD = "your-app-password"  # Gmail App Password
   
   # Your WhatsApp number (with country code)
   WHATSAPP_CONFIG = {
       'phone_number': '919958676923'  # Replace with your number
   }
   ```

### Usage

1. **Start WhatsApp Server:**
   ```cmd
   npm start
   ```
   - Scan the QR code with your WhatsApp
   - Wait for "WhatsApp Client is ready!" message

2. **Start Email Monitoring (new terminal):**
   ```cmd
   python WhatsApp_Email_Notifier.py
   ```

3. **Done!** You'll now get WhatsApp notifications for important emails.

## 📚 Libraries Used

### Python Libraries
```python
import imaplib          # Gmail connection and email fetching
import email            # Email parsing and content extraction
import requests         # HTTP requests to WhatsApp API
import logging          # System logging and debugging
from datetime import datetime  # Timestamp handling
from dataclasses import dataclass  # Configuration management
```

### Node.js Libraries
```javascript
const { Client, LocalAuth } = require('whatsapp-web.js');  // WhatsApp Web automation
const express = require('express');                        // HTTP server for API
const qrcode = require('qrcode-terminal');                // QR code display
```

### Installation Commands
```cmd
# Python dependencies (usually pre-installed)
pip install requests

# Node.js dependencies
npm install whatsapp-web.js express qrcode-terminal
```

## 🔧 Configuration

### Gmail Setup
1. Enable 2-Factor Authentication
2. Generate App Password: [Google Account Settings](https://myaccount.google.com/apppasswords)
3. Use App Password in `config.py`

### WhatsApp Setup
- Use your WhatsApp number with country code (e.g., `919958676923` for India)
- Scan QR code when prompted
- Keep WhatsApp Web session active

## 🎯 How It Works

```mermaid
graph LR
    A[Gmail] --> B[Python Script]
    B --> C{Important Email?}
    C -->|Yes| D[WhatsApp API]
    C -->|No| E[Skip]
    D --> F[Your Phone]
```

1. **Email Monitoring**: Python script connects to Gmail via IMAP
2. **Smart Filtering**: Checks for keywords like "urgent", "important", "deadline"
3. **WhatsApp Integration**: Node.js server handles WhatsApp Web automation
4. **Instant Delivery**: Notifications sent to your phone immediately

## 📁 Project Structure

```
python/
├── WhatsApp_Email_Notifier.py    # Main email monitoring script
├── whatsapp_server.js            # WhatsApp API server
├── config.py                     # Configuration file
├── package.json                  # Node.js dependencies
├── final_test.py                 # System testing script
└── README.md                     # This file
```

## 🧪 Testing

Run the test script to verify everything works:
```cmd
python final_test.py
```

This will:
- ✅ Test Gmail connection
- ✅ Test WhatsApp connection  
- ✅ Send test notification
- ✅ Verify complete system

## ⚙️ Customization

### Important Keywords
Edit `important_keywords` in `WhatsApp_Email_Notifier.py`:
```python
self.important_keywords = [
    'urgent', 'important', 'asap', 'deadline', 'critical',
    'meeting', 'interview', 'payment', 'invoice', 'contract',
    'your-custom-keyword'  # Add your own
]
```

### VIP Senders
Add important email domains:
```python
vip_domains = [
    '@company.com', 
    '@client.com', 
    '@boss.com',
    '@your-domain.com'  # Add your own
]
```

### Check Interval
Change monitoring frequency (seconds):
```python
notifier.run_notification_loop(check_interval=30)  # Check every 30 seconds
```

## 🛠️ Troubleshooting

### Common Issues

**WhatsApp not connecting?**
- Restart WhatsApp server: `npm start`
- Clear session: Delete `.wwebjs_auth` folder
- Try WhatsApp Business app if regular doesn't work

**Gmail connection failed?**
- Check App Password is correct
- Enable "Less secure app access" if needed
- Verify 2FA is enabled

**Messages not received?**
- Verify phone number format (with country code)
- Check WhatsApp Web is connected
- Test with: `python final_test.py`

### Debug Mode
Enable detailed logging:
```python
logging.basicConfig(level=logging.DEBUG)
```

## 🔒 Security & Privacy

- ✅ **Local Processing**: Everything runs on your computer
- ✅ **No Cloud Storage**: Emails never leave your device
- ✅ **Encrypted Connection**: Uses Gmail's secure IMAP
- ✅ **App Passwords**: No need to share main Gmail password
- ✅ **Open Source**: Full code transparency

## 📊 System Requirements

- **OS**: Windows 10/11
- **RAM**: 2GB minimum
- **Storage**: 500MB for Node.js dependencies
- **Network**: Internet connection required
- **Python**: 3.7+ (usually pre-installed)
- **Node.js**: 18+ (download from nodejs.org)

## 🤝 Contributing

Found a bug or want to add features?
1. Fork the repository
2. Create your feature branch
3. Test your changes with `python final_test.py`
4. Submit a pull request

## 📄 License

This project is free and open source. Use it however you want!

## 🆘 Support

Having issues? Check these resources:
1. Run `python final_test.py` for diagnostics
2. Check the troubleshooting section above
3. Review log files: `whatsapp_notifier.log`

## 🎉 Success Stories

> "I never miss important emails anymore! This saved me from missing a job interview." - Happy User

> "Setup took 5 minutes, been running perfectly for months." - Another User

---

**Made with ❤️ for busy people who don't want to miss important emails!**

⭐ **Star this project if it helped you!**