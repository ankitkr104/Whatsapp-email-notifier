#!/usr/bin/env python3
"""
Try sending message to 'me' (yourself)
"""

import requests

def send_to_me():
    """Send message to yourself using 'me' identifier"""
    
    formats_to_try = [
        "me",
        "me@c.us",
        "status@broadcast",
    ]
    
    for chat_id in formats_to_try:
        print(f"🧪 Trying to send to: {chat_id}")
        
        data = {
            "session": "default",
            "chatId": chat_id,
            "text": f"🧪 Test message to {chat_id} - can you see this?"
        }
        
        try:
            response = requests.post("http://localhost:3001/api/sendText", json=data, timeout=10)
            print(f"Status: {response.status_code}")
            print(f"Response: {response.text}")
            
            if response.status_code == 200:
                print("✅ Message sent!")
            else:
                print("❌ Failed")
                
        except Exception as e:
            print(f"❌ Error: {e}")
        
        print("-" * 30)

if __name__ == "__main__":
    print("🔍 Trying to send message to 'me'")
    print("=" * 40)
    send_to_me()
    print("\n📱 Check your WhatsApp!")