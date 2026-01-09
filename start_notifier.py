#!/usr/bin/env python3
"""
Start the WhatsApp Email Notifier with better error handling
"""

import sys
import traceback
from WhatsApp_Email_Notifier import main

if __name__ == "__main__":
    try:
        print("🚀 Starting WhatsApp Email Notifier...")
        print("📧 Monitoring your Gmail for important emails...")
        print("📱 Will send WhatsApp notifications when found")
        print("⏹️  Press Ctrl+C to stop")
        print("-" * 50)
        
        main()
        
    except KeyboardInterrupt:
        print("\n⏹️  Email notifier stopped by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nFull error details:")
        traceback.print_exc()
        input("\nPress Enter to exit...")