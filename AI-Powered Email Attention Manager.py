import imaplib
import email
from config import EMAIL, PASSWORD, IMAP_SERVER

def fetch_latest_emails(limit=5):
    """Fetch the latest emails from the inbox"""
    try:
        mail = imaplib.IMAP4_SSL(IMAP_SERVER)
        mail.login(EMAIL, PASSWORD)
        mail.select("inbox")

        _, data = mail.search(None, "ALL")
        email_ids = data[0].split()[-limit:]

        emails = []
        for e_id in email_ids:
            _, msg_data = mail.fetch(e_id, "(RFC822)")
            msg = email.message_from_bytes(msg_data[0][1])

            subject = msg["subject"]
            sender = msg["from"]
            body = ""

            if msg.is_multipart():
                for part in msg.walk():
                    if part.get_content_type() == "text/plain":
                        body = part.get_payload(decode=True).decode(errors="ignore")
            else:
                body = msg.get_payload(decode=True).decode(errors="ignore")

            emails.append({
                "subject": subject,
                "sender": sender,
                "body": body[:1000]  # keep it light
            })

        mail.logout()
        return emails
    
    except Exception as e:
        print(f"Error fetching emails: {e}")
        return []

def analyze_email_priority(email_data):
    """Simple AI-like priority analysis"""
    priority_score = 0
    
    # Check subject for urgent keywords
    urgent_keywords = ["urgent", "asap", "important", "deadline", "emergency"]
    if email_data["subject"]:
        subject_lower = email_data["subject"].lower()
        for keyword in urgent_keywords:
            if keyword in subject_lower:
                priority_score += 10
    
    # Check for work-related emails
    work_keywords = ["meeting", "project", "report", "deadline", "client"]
    if email_data["body"]:
        body_lower = email_data["body"].lower()
        for keyword in work_keywords:
            if keyword in body_lower:
                priority_score += 5
    
    # Determine priority level
    if priority_score >= 15:
        return "HIGH"
    elif priority_score >= 5:
        return "MEDIUM"
    else:
        return "LOW"

def display_emails(emails):
    """Display emails with priority analysis"""
    print("\n" + "="*60)
    print("📧 AI-POWERED EMAIL ATTENTION MANAGER")
    print("="*60)
    
    if not emails:
        print("❌ No emails found or connection failed.")
        return
    
    for i, email_data in enumerate(emails, 1):
        priority = analyze_email_priority(email_data)
        
        # Color coding for priority
        priority_icon = {
            "HIGH": "🔴",
            "MEDIUM": "🟡", 
            "LOW": "🟢"
        }
        
        print(f"\n📨 Email {i} - {priority_icon[priority]} {priority} PRIORITY")
        print("-" * 40)
        print(f"📤 From: {email_data['sender']}")
        print(f"📋 Subject: {email_data['subject']}")
        print(f"📄 Preview: {email_data['body'][:100]}...")
        print("-" * 40)

def main():
    """Main function to run the email manager"""
    print("🚀 Starting AI-Powered Email Attention Manager...")
    
    # Check if config is set up
    if EMAIL == "your_email@gmail.com":
        print("\n❌ Please configure your email credentials in config.py")
        print("📝 Steps to set up:")
        print("1. Edit config.py with your email address")
        print("2. Use an app password (not your regular password)")
        print("3. For Gmail: Enable 2FA and generate an app password")
        return
    
    print(f"📧 Connecting to {IMAP_SERVER}...")
    emails = fetch_latest_emails(limit=5)
    display_emails(emails)
    
    print(f"\n✅ Analysis complete! Processed {len(emails)} emails.")

if __name__ == "__main__":
    main()
