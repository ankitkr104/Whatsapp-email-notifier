#!/usr/bin/env python3
"""
Email Automation Tools
Automate common email tasks: Auto-reply, Email forwarding, Bulk operations
"""

import imaplib
import smtplib
import email
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime, timedelta
import time

# ============================================================================
# CONFIGURATION
# ============================================================================

EMAIL = "itx.ankit.kr@gmail.com"
PASSWORD = "ctkn kjic sbjk zsgq"
IMAP_SERVER = "imap.gmail.com"
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

# ============================================================================
# EMAIL AUTOMATION FUNCTIONS
# ============================================================================

def send_email(to_email, subject, body, reply_to_id=None):
    """Send an email"""
    try:
        msg = MIMEMultipart()
        msg['From'] = EMAIL
        msg['To'] = to_email
        msg['Subject'] = subject
        
        if reply_to_id:
            msg['In-Reply-To'] = reply_to_id
            msg['References'] = reply_to_id
        
        msg.attach(MIMEText(body, 'plain'))
        
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(EMAIL, PASSWORD)
        server.send_message(msg)
        server.quit()
        
        print(f"✅ Email sent to {to_email}")
        return True
    
    except Exception as e:
        print(f"❌ Failed to send email: {e}")
        return False

def auto_reply_to_emails(keywords=None, reply_template=None):
    """Automatically reply to emails containing specific keywords"""
    if not keywords:
        keywords = ["urgent", "help", "support", "question"]
    
    if not reply_template:
        reply_template = """
Thank you for your email. This is an automated response.

I have received your message and will get back to you within 24 hours.

If this is urgent, please call me directly.

Best regards,
AI Email Assistant
        """.strip()
    
    try:
        # Connect to IMAP
        mail = imaplib.IMAP4_SSL(IMAP_SERVER)
        mail.login(EMAIL, PASSWORD)
        mail.select("inbox")
        
        # Search for unread emails from today
        today = datetime.now().strftime("%d-%b-%Y")
        _, data = mail.search(None, f'(UNSEEN SINCE "{today}")')
        
        if not data[0]:
            print("📭 No new emails to process")
            return
        
        email_ids = data[0].split()
        print(f"📧 Processing {len(email_ids)} unread emails...")
        
        replied_count = 0
        
        for e_id in email_ids:
            _, msg_data = mail.fetch(e_id, "(RFC822)")
            msg = email.message_from_bytes(msg_data[0][1])
            
            subject = msg.get("subject", "").lower()
            sender = msg.get("from", "")
            message_id = msg.get("Message-ID", "")
            
            # Check if email contains keywords
            should_reply = any(keyword.lower() in subject for keyword in keywords)
            
            if should_reply and sender != EMAIL:  # Don't reply to yourself
                reply_subject = f"Re: {msg.get('subject', 'Your Email')}"
                
                if send_email(sender, reply_subject, reply_template, message_id):
                    replied_count += 1
                    print(f"📤 Auto-replied to: {sender}")
                
                time.sleep(1)  # Rate limiting
        
        mail.logout()
        print(f"✅ Auto-replied to {replied_count} emails")
        
    except Exception as e:
        print(f"❌ Auto-reply error: {e}")

def forward_important_emails(forward_to, importance_keywords=None):
    """Forward important emails to another address"""
    if not importance_keywords:
        importance_keywords = ["urgent", "critical", "emergency", "asap", "deadline"]
    
    try:
        mail = imaplib.IMAP4_SSL(IMAP_SERVER)
        mail.login(EMAIL, PASSWORD)
        mail.select("inbox")
        
        # Search for recent emails
        since_date = (datetime.now() - timedelta(hours=6)).strftime("%d-%b-%Y")
        _, data = mail.search(None, f'(SINCE "{since_date}")')
        
        if not data[0]:
            print("📭 No recent emails to check")
            return
        
        email_ids = data[0].split()[-10:]  # Check last 10 emails
        forwarded_count = 0
        
        for e_id in email_ids:
            _, msg_data = mail.fetch(e_id, "(RFC822)")
            msg = email.message_from_bytes(msg_data[0][1])
            
            subject = msg.get("subject", "").lower()
            sender = msg.get("from", "")
            original_body = ""
            
            # Extract body
            if msg.is_multipart():
                for part in msg.walk():
                    if part.get_content_type() == "text/plain":
                        try:
                            original_body = part.get_payload(decode=True).decode(errors="ignore")
                            break
                        except:
                            continue
            else:
                try:
                    original_body = msg.get_payload(decode=True).decode(errors="ignore")
                except:
                    original_body = "Could not decode email body"
            
            # Check if email is important
            is_important = any(keyword in subject or keyword in original_body.lower() 
                             for keyword in importance_keywords)
            
            if is_important:
                forward_subject = f"[FORWARDED - IMPORTANT] {msg.get('subject', 'Important Email')}"
                forward_body = f"""
This email was automatically forwarded because it contains important keywords.

Original From: {sender}
Original Subject: {msg.get('subject', 'No Subject')}
Original Date: {msg.get('date', 'Unknown')}

--- Original Message ---
{original_body[:1000]}
                """.strip()
                
                if send_email(forward_to, forward_subject, forward_body):
                    forwarded_count += 1
                    print(f"📤 Forwarded important email from: {sender}")
                
                time.sleep(1)  # Rate limiting
        
        mail.logout()
        print(f"✅ Forwarded {forwarded_count} important emails to {forward_to}")
        
    except Exception as e:
        print(f"❌ Forward error: {e}")

def bulk_mark_as_read(sender_filter=None, subject_filter=None):
    """Bulk mark emails as read based on filters"""
    try:
        mail = imaplib.IMAP4_SSL(IMAP_SERVER)
        mail.login(EMAIL, PASSWORD)
        mail.select("inbox")
        
        # Build search criteria
        search_criteria = ["UNSEEN"]
        
        if sender_filter:
            search_criteria.append(f'FROM "{sender_filter}"')
        
        if subject_filter:
            search_criteria.append(f'SUBJECT "{subject_filter}"')
        
        search_string = " ".join(search_criteria)
        _, data = mail.search(None, f'({search_string})')
        
        if not data[0]:
            print("📭 No emails found matching criteria")
            return
        
        email_ids = data[0].split()
        print(f"📧 Found {len(email_ids)} emails matching criteria")
        
        # Mark as read
        for e_id in email_ids:
            mail.store(e_id, '+FLAGS', '\\Seen')
        
        mail.logout()
        print(f"✅ Marked {len(email_ids)} emails as read")
        
    except Exception as e:
        print(f"❌ Bulk mark error: {e}")

def delete_old_promotional_emails(days_old=30):
    """Delete old promotional emails to clean up inbox"""
    try:
        mail = imaplib.IMAP4_SSL(IMAP_SERVER)
        mail.login(EMAIL, PASSWORD)
        mail.select("inbox")
        
        # Calculate date threshold
        threshold_date = (datetime.now() - timedelta(days=days_old)).strftime("%d-%b-%Y")
        
        # Search for old emails with promotional keywords
        promo_keywords = ["unsubscribe", "promotion", "deal", "offer", "sale", "marketing"]
        
        deleted_count = 0
        
        for keyword in promo_keywords:
            _, data = mail.search(None, f'(BEFORE "{threshold_date}" BODY "{keyword}")')
            
            if data[0]:
                email_ids = data[0].split()
                
                for e_id in email_ids:
                    # Move to trash (mark as deleted)
                    mail.store(e_id, '+FLAGS', '\\Deleted')
                    deleted_count += 1
        
        # Expunge to permanently delete
        mail.expunge()
        mail.logout()
        
        print(f"✅ Deleted {deleted_count} old promotional emails (older than {days_old} days)")
        
    except Exception as e:
        print(f"❌ Delete error: {e}")

def email_digest_summary():
    """Generate and send a daily email digest"""
    try:
        # Fetch today's emails
        mail = imaplib.IMAP4_SSL(IMAP_SERVER)
        mail.login(EMAIL, PASSWORD)
        mail.select("inbox")
        
        today = datetime.now().strftime("%d-%b-%Y")
        _, data = mail.search(None, f'(SINCE "{today}")')
        
        if not data[0]:
            print("📭 No emails today for digest")
            return
        
        email_ids = data[0].split()
        
        # Categorize emails
        categories = {
            "🔴 High Priority": [],
            "💼 Work Related": [],
            "🔒 Security": [],
            "📰 News/Updates": [],
            "🎯 Promotional": []
        }
        
        for e_id in email_ids:
            _, msg_data = mail.fetch(e_id, "(RFC822)")
            msg = email.message_from_bytes(msg_data[0][1])
            
            subject = msg.get("subject", "No Subject")
            sender = msg.get("from", "Unknown")
            
            # Simple categorization
            subject_lower = subject.lower()
            sender_lower = sender.lower()
            
            if any(word in subject_lower for word in ["urgent", "important", "asap"]):
                categories["🔴 High Priority"].append(f"• {subject} (from {sender})")
            elif any(word in subject_lower for word in ["meeting", "project", "work"]):
                categories["💼 Work Related"].append(f"• {subject} (from {sender})")
            elif any(word in sender_lower for word in ["security", "noreply", "admin"]):
                categories["🔒 Security"].append(f"• {subject} (from {sender})")
            elif any(word in subject_lower for word in ["newsletter", "update", "news"]):
                categories["📰 News/Updates"].append(f"• {subject} (from {sender})")
            else:
                categories["🎯 Promotional"].append(f"• {subject} (from {sender})")
        
        mail.logout()
        
        # Generate digest
        digest_body = f"""
📧 Daily Email Digest - {datetime.now().strftime('%Y-%m-%d')}

Total emails received today: {len(email_ids)}

"""
        
        for category, emails in categories.items():
            if emails:
                digest_body += f"\n{category} ({len(emails)} emails):\n"
                digest_body += "\n".join(emails[:5])  # Show max 5 per category
                if len(emails) > 5:
                    digest_body += f"\n... and {len(emails) - 5} more"
                digest_body += "\n"
        
        digest_body += f"""

📊 Summary:
• High Priority: {len(categories['🔴 High Priority'])} emails
• Work Related: {len(categories['💼 Work Related'])} emails  
• Security: {len(categories['🔒 Security'])} emails
• News/Updates: {len(categories['📰 News/Updates'])} emails
• Promotional: {len(categories['🎯 Promotional'])} emails

Generated by AI Email Manager at {datetime.now().strftime('%H:%M:%S')}
        """
        
        # Send digest to yourself
        digest_subject = f"📧 Daily Email Digest - {datetime.now().strftime('%Y-%m-%d')}"
        
        if send_email(EMAIL, digest_subject, digest_body):
            print("✅ Daily digest sent successfully")
        
    except Exception as e:
        print(f"❌ Digest error: {e}")

# ============================================================================
# MAIN AUTOMATION MENU
# ============================================================================

def print_automation_menu():
    """Print automation menu"""
    print("\n🤖 EMAIL AUTOMATION TOOLS:")
    print("1. 📤 Auto-Reply to Keywords")
    print("2. 📨 Forward Important Emails")
    print("3. ✅ Bulk Mark as Read")
    print("4. 🗑️  Delete Old Promotional Emails")
    print("5. 📊 Generate Daily Digest")
    print("6. ⚙️  Custom Automation")
    print("7. 🔄 Run All Automations")
    print("8. ❌ Back to Main Menu")

def main():
    """Main automation function"""
    print("="*70)
    print("🤖 EMAIL AUTOMATION TOOLS")
    print("   Automate Your Email Workflow")
    print("="*70)
    
    while True:
        print_automation_menu()
        
        try:
            choice = input("\n🔢 Enter your choice (1-8): ").strip()
            
            if choice == "1":
                keywords = input("Enter keywords to auto-reply to (comma-separated) or press Enter for default: ").strip()
                if keywords:
                    keywords = [k.strip() for k in keywords.split(",")]
                else:
                    keywords = None
                
                auto_reply_to_emails(keywords)
            
            elif choice == "2":
                forward_to = input("Enter email address to forward important emails to: ").strip()
                if forward_to:
                    forward_important_emails(forward_to)
                else:
                    print("❌ Email address required")
            
            elif choice == "3":
                print("Bulk mark as read options:")
                sender = input("Filter by sender (or press Enter to skip): ").strip()
                subject = input("Filter by subject (or press Enter to skip): ").strip()
                
                bulk_mark_as_read(
                    sender_filter=sender if sender else None,
                    subject_filter=subject if subject else None
                )
            
            elif choice == "4":
                days = input("Delete promotional emails older than how many days? (default: 30): ").strip()
                try:
                    days = int(days) if days else 30
                    delete_old_promotional_emails(days)
                except ValueError:
                    print("❌ Invalid number of days")
            
            elif choice == "5":
                email_digest_summary()
            
            elif choice == "6":
                print("🔧 Custom automation options:")
                print("1. Set up vacation auto-reply")
                print("2. Create email forwarding rule")
                print("3. Schedule periodic cleanup")
                print("💡 Feature coming soon!")
            
            elif choice == "7":
                print("🔄 Running all automations...")
                auto_reply_to_emails()
                email_digest_summary()
                delete_old_promotional_emails(30)
                print("✅ All automations completed!")
            
            elif choice == "8":
                break
            
            else:
                print("❌ Invalid choice. Please enter 1-8.")
        
        except KeyboardInterrupt:
            print("\n\n👋 Returning to main menu...")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()