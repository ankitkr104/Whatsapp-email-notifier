# 🆓 FREE WhatsApp API Setup Guide

## WAHA - Completely Free WhatsApp API (Recommended)

WAHA is **100% FREE** with no limits on messages or time! It runs locally on your computer.

### ✅ What You Get:
- **FREE Forever** - No subscription, no limits
- **Self-hosted** - Runs on your computer
- **No registration** required
- **HTTP REST API** - Works with Python
- **All WhatsApp features** - Text, images, groups, etc.

---

## 🚀 Quick Setup (5 minutes)

### Step 1: Install Docker
1. Download Docker Desktop: https://www.docker.com/products/docker-desktop/
2. Install and start Docker Desktop
3. Verify installation: Open Command Prompt and run:
   ```cmd
   docker --version
   ```

### Step 2: Start WAHA (One Command!)
Open Command Prompt and run:
```cmd
docker run -it --rm -p 3000:3000/tcp devlikeapro/waha
```

### Step 3: Connect Your WhatsApp
1. Open browser: http://localhost:3000
2. Click "Start Session"
3. Scan QR code with your WhatsApp app
4. Done! Your WhatsApp is connected

### Step 4: Test Your Setup
Run the test script:
```cmd
cd python
python test_whatsapp.py
```

---

## 🔧 Configuration Already Done!

Your `config.py` is already configured for WAHA:
```python
WHATSAPP_CONFIG = {
    'api_url': 'http://localhost:3000/api/sendText',
    'phone_number': '+919958676923',  # Your number
    'api_key': ''  # Not needed for WAHA
}
```

---

## 🧪 Testing

### Manual Test:
```python
import requests

# Send test message
response = requests.post('http://localhost:3000/api/sendText', json={
    'session': 'default',
    'chatId': '+919958676923@c.us',
    'text': 'Hello from Python!'
})
print(response.json())
```

### Automated Test:
```cmd
python test_whatsapp.py
```

---

## 🎯 Start Email Notifier

Once WAHA is running and tested:
```cmd
python WhatsApp_Email_Notifier.py
```

---

## 📱 WAHA Features

- ✅ Send/receive text messages
- ✅ Send images, documents, videos
- ✅ Group messaging
- ✅ Contact management
- ✅ Message status (sent, delivered, read)
- ✅ Webhooks for incoming messages
- ✅ Multiple sessions

---

## 🔄 Alternative: Docker Compose (Persistent)

Create `docker-compose.yml`:
```yaml
version: '3.8'
services:
  waha:
    image: devlikeapro/waha
    ports:
      - "3000:3000"
    volumes:
      - ./waha-data:/app/.sessions
    restart: unless-stopped
```

Run:
```cmd
docker-compose up -d
```

---

## 🆓 Alternative Free Options

### Option 2: whatsapp-web.js (Node.js)
```bash
# Install Node.js first
npm install whatsapp-web.js
```

### Option 3: Baileys (Lightweight)
```bash
npm install @whiskeysockets/baileys
```

---

## 🛠️ Troubleshooting

### WAHA Not Starting?
1. Check Docker is running: `docker ps`
2. Check port 3000 is free: `netstat -an | findstr 3000`
3. Restart Docker Desktop

### WhatsApp Not Connecting?
1. Make sure WhatsApp Web works in browser
2. Try refreshing QR code
3. Use WhatsApp Business app if regular doesn't work

### Messages Not Sending?
1. Check WAHA is running: http://localhost:3000
2. Verify session is active
3. Check phone number format: `+919958676923@c.us`

---

## 💡 Pro Tips

1. **Keep WAHA Running**: Don't close the Docker container
2. **Phone Format**: Always use international format (+country code)
3. **Session Management**: WAHA saves your session automatically
4. **Multiple Numbers**: You can run multiple WAHA instances on different ports

---

## 🎉 You're All Set!

Your completely FREE WhatsApp API is ready! No subscriptions, no limits, no costs.

**Next Steps:**
1. Start WAHA: `docker run -it --rm -p 3000:3000/tcp devlikeapro/waha`
2. Connect WhatsApp: http://localhost:3000
3. Test: `python test_whatsapp.py`
4. Run notifier: `python WhatsApp_Email_Notifier.py`

Enjoy your free email notifications! 🚀