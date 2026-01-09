#!/usr/bin/env python3
"""
AI-Powered Email Attention Manager - Complete Standalone Version
Analyzes your emails and prioritizes them using AI-like algorithms
"""

import imaplib
import email
import sys
from datetime import datetime

# ============================================================================
# CONFIGURATION SECTION - UPDATE WITH YOUR EMAIL CREDENTIALS
# ============================================================================

EMAIL = "itx.ankit.kr@gmail.com"
PASSWORD = "ctkn kjic sbjk zsgq"  # Use app password for Gmail
IMAP_SERVER = "imap.gmail.com"

# For other email providers, change IMAP_SERVER to:
# Outlook: "outlook.office365.com"
# Yahoo: "imap.mail.yahoo.com"
# Apple: "imap.mail.me.com"

# ============================================================================
# EMAIL FETCHING FUNCTIONS
# ============================================================================

def fetch_latest_emails(limit=10):
    """
    Fetch the latest emails from the inbox
    
    Args:
        limit (int): Number of emails to fetch (default: 10)
    
    Returns:
        list: List of email dictionaries with subject, sender, body, and date
    """
    try:
        print(f"📧 Connecting to {IMAP_SERVER} with {EMAIL}...")
        
        # Connect to IMAP server
        mail = imaplib.IMAP4_SSL(IMAP_SERVER)
        mail.login(EMAIL, PASSWORD)
        mail.select("inbox")

        # Search for all emails and get the latest ones
        _, data = mail.search(None, "ALL")
        email_ids = data[0].split()[-limit:]

        emails = []
        print(f"📥 Fetching {len(email_ids)} emails...")
        
        for i, e_id in enumerate(email_ids, 1):
            print(f"   Processing email {i}/{len(email_ids)}...", end='\r')
            
            _, msg_data = mail.fetch(e_id, "(RFC822)")
            msg = email.message_from_bytes(msg_data[0][1])

            # Extract email components
            subject = msg.get("subject", "No Subject")
            sender = msg.get("from", "Unknown Sender")
            date = msg.get("date", "Unknown Date")
            body = ""

            # Extract body content
            if msg.is_multipart():
                for part in msg.walk():
                    if part.get_content_type() == "text/plain":
                        try:
                            body = part.get_payload(decode=True).decode(errors="ignore")
                            break
                        except:
                            continue
            else:
                try:
                    body = msg.get_payload(decode=True).decode(errors="ignore")
                except:
                    body = "Could not decode email body"

            emails.append({
                "id": e_id.decode(),
                "subject": subject,
                "sender": sender,
                "date": date,
                "body": body[:2000] if body else "No content"  # Limit body length
            })

        mail.logout()
        print(f"\n✅ Successfully fetched {len(emails)} emails!")
        return emails
    
    except imaplib.IMAP4.error as e:
        print(f"❌ IMAP Error: {e}")
        print("💡 Check your email credentials and app password")
        return []
    except Exception as e:
        print(f"❌ Error fetching emails: {e}")
        return []

# ============================================================================
# AI ANALYSIS FUNCTIONS
# ============================================================================

def analyze_email_priority(email_data):
    """
    Analyze email priority using AI-like keyword detection and scoring
    
    Args:
        email_data (dict): Email data containing subject, sender, and body
    
    Returns:
        tuple: (priority_level, priority_score, reasons)
    """
    priority_score = 0
    reasons = []
    
    # Convert to lowercase for analysis
    subject = (email_data.get("subject") or "").lower()
    body = (email_data.get("body") or "").lower()
    sender = (email_data.get("sender") or "").lower()
    
    # HIGH PRIORITY KEYWORDS (Score: +15 each)
    high_priority_keywords = [
        "urgent", "asap", "emergency", "critical", "immediate", 
        "deadline today", "action required", "time sensitive"
    ]
    
    for keyword in high_priority_keywords:
        if keyword in subject or keyword in body:
            priority_score += 15
            reasons.append(f"Contains urgent keyword: '{keyword}'")
    
    # MEDIUM PRIORITY KEYWORDS (Score: +8 each)
    medium_priority_keywords = [
        "meeting", "deadline", "project", "report", "client", 
        "interview", "presentation", "review", "approval"
    ]
    
    for keyword in medium_priority_keywords:
        if keyword in subject or keyword in body:
            priority_score += 8
            reasons.append(f"Work-related keyword: '{keyword}'")
    
    # SENDER-BASED PRIORITY (Score: +10 for important senders)
    important_senders = [
        "boss", "manager", "ceo", "director", "hr", "admin",
        "noreply", "support", "security", "billing"
    ]
    
    for sender_type in important_senders:
        if sender_type in sender:
            if sender_type in ["noreply", "support", "security", "billing"]:
                priority_score += 5
                reasons.append(f"System/Service email from: {sender_type}")
            else:
                priority_score += 10
                reasons.append(f"Important sender: {sender_type}")
    
    # SUBJECT LINE ANALYSIS (Score: +5 for action words)
    action_words = ["please", "request", "confirm", "verify", "update", "respond"]
    for word in action_words:
        if word in subject:
            priority_score += 5
            reasons.append(f"Action required: '{word}'")
    
    # NEGATIVE PRIORITY (Score: -5 for promotional content)
    promotional_keywords = [
        "unsubscribe", "promotion", "deal", "offer", "sale", 
        "discount", "marketing", "newsletter"
    ]
    
    for keyword in promotional_keywords:
        if keyword in subject or keyword in body:
            priority_score -= 5
            reasons.append(f"Promotional content: '{keyword}'")
    
    # Determine final priority level
    if priority_score >= 20:
        return "CRITICAL", priority_score, reasons
    elif priority_score >= 10:
        return "HIGH", priority_score, reasons
    elif priority_score >= 5:
        return "MEDIUM", priority_score, reasons
    else:
        return "LOW", priority_score, reasons

def analyze_email_category(email_data):
    """
    Categorize emails by type
    
    Args:
        email_data (dict): Email data
    
    Returns:
        str: Email category
    """
    subject = (email_data.get("subject") or "").lower()
    body = (email_data.get("body") or "").lower()
    sender = (email_data.get("sender") or "").lower()
    
    # Define categories with keywords
    categories = {
        "🔒 Security": ["security", "password", "login", "verification", "2fa", "suspicious"],
        "💼 Work": ["meeting", "project", "deadline", "client", "report", "presentation"],
        "🛒 Shopping": ["order", "shipping", "delivery", "purchase", "receipt", "invoice"],
        "📱 Social": ["facebook", "twitter", "linkedin", "instagram", "notification"],
        "📰 Newsletter": ["newsletter", "unsubscribe", "weekly", "monthly", "digest"],
        "🎯 Promotional": ["sale", "discount", "offer", "deal", "promotion", "marketing"],
        "🏦 Financial": ["bank", "payment", "billing", "statement", "transaction", "account"],
        "📧 Personal": ["friend", "family", "personal", "birthday", "invitation"]
    }
    
    # Check each category
    for category, keywords in categories.items():
        for keyword in keywords:
            if keyword in subject or keyword in sender:
                return category
    
    return "📄 General"

# ============================================================================
# DISPLAY FUNCTIONS
# ============================================================================

def display_email_summary(emails):
    """Display a summary of email analysis"""
    if not emails:
        return
    
    # Count by priority
    priority_counts = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0}
    category_counts = {}
    
    for email_data in emails:
        priority, _, _ = analyze_email_priority(email_data)
        category = analyze_email_category(email_data)
        
        priority_counts[priority] += 1
        category_counts[category] = category_counts.get(category, 0) + 1
    
    print("\n" + "="*70)
    print("📊 EMAIL ANALYSIS SUMMARY")
    print("="*70)
    
    print(f"📧 Total Emails Analyzed: {len(emails)}")
    print(f"⏰ Analysis Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    print("\n🎯 PRIORITY DISTRIBUTION:")
    priority_icons = {"CRITICAL": "🚨", "HIGH": "🔴", "MEDIUM": "🟡", "LOW": "🟢"}
    for priority, count in priority_counts.items():
        if count > 0:
            print(f"   {priority_icons[priority]} {priority}: {count} emails")
    
    print("\n📂 CATEGORY DISTRIBUTION:")
    for category, count in sorted(category_counts.items()):
        print(f"   {category}: {count} emails")

def display_emails_detailed(emails):
    """Display detailed email analysis"""
    print("\n" + "="*70)
    print("📧 DETAILED EMAIL ANALYSIS")
    print("="*70)
    
    if not emails:
        print("❌ No emails found or connection failed.")
        return
    
    # Sort emails by priority score (highest first)
    emails_with_priority = []
    for email_data in emails:
        priority, score, reasons = analyze_email_priority(email_data)
        category = analyze_email_category(email_data)
        emails_with_priority.append((email_data, priority, score, reasons, category))
    
    # Sort by priority score (descending)
    emails_with_priority.sort(key=lambda x: x[2], reverse=True)
    
    for i, (email_data, priority, score, reasons, category) in enumerate(emails_with_priority, 1):
        # Priority icons
        priority_icons = {
            "CRITICAL": "🚨",
            "HIGH": "🔴", 
            "MEDIUM": "🟡",
            "LOW": "🟢"
        }
        
        print(f"\n📨 Email {i} - {priority_icons[priority]} {priority} PRIORITY (Score: {score})")
        print(f"📂 Category: {category}")
        print("-" * 50)
        print(f"📤 From: {email_data['sender']}")
        print(f"📋 Subject: {email_data['subject']}")
        print(f"📅 Date: {email_data['date']}")
        
        # Show preview of body content
        body_preview = email_data['body'][:150].replace('\n', ' ').strip()
        if len(email_data['body']) > 150:
            body_preview += "..."
        print(f"📄 Preview: {body_preview}")
        
        # Show AI reasoning
        if reasons:
            print(f"🤖 AI Analysis: {', '.join(reasons[:2])}")  # Show first 2 reasons
        
        print("-" * 50)

def display_priority_emails_only(emails, min_priority="MEDIUM"):
    """Display only high priority emails"""
    priority_order = {"LOW": 0, "MEDIUM": 1, "HIGH": 2, "CRITICAL": 3}
    min_score = priority_order.get(min_priority, 1)
    
    high_priority_emails = []
    for email_data in emails:
        priority, score, reasons = analyze_email_priority(email_data)
        if priority_order.get(priority, 0) >= min_score:
            high_priority_emails.append((email_data, priority, score, reasons))
    
    if not high_priority_emails:
        print(f"\n✅ No emails found with {min_priority}+ priority. You're all caught up!")
        return
    
    print(f"\n🎯 HIGH PRIORITY EMAILS ({min_priority}+ only)")
    print("="*50)
    
    for i, (email_data, priority, score, reasons) in enumerate(high_priority_emails, 1):
        priority_icons = {"CRITICAL": "🚨", "HIGH": "🔴", "MEDIUM": "🟡"}
        print(f"\n{priority_icons[priority]} {priority} - {email_data['subject']}")
        print(f"   From: {email_data['sender']}")
        if reasons:
            print(f"   Why: {reasons[0]}")

# ============================================================================
# MAIN PROGRAM
# ============================================================================

def print_header():
    """Print program header"""
    print("="*70)
    print("🤖 AI-POWERED EMAIL ATTENTION MANAGER")
    print("   Intelligent Email Priority Analysis & Management")
    print("="*70)

def print_menu():
    """Print menu options"""
    print("\n📋 ANALYSIS OPTIONS:")
    print("1. 📊 Quick Summary")
    print("2. 📧 Detailed Analysis (All Emails)")
    print("3. 🎯 High Priority Only")
    print("4. 🔄 Refresh Emails")
    print("5. ❌ Exit")

def main():
    """Main function to run the email manager"""
    print_header()
    
    # Check configuration
    if EMAIL == "your_email@gmail.com" or not EMAIL or not PASSWORD:
        print("\n❌ Please configure your email credentials at the top of this file")
        print("📝 Update the EMAIL and PASSWORD variables with your credentials")
        print("💡 For Gmail, use an App Password (not your regular password)")
        return
    
    # Initial email fetch
    emails = fetch_latest_emails(limit=10)
    
    if not emails:
        print("\n❌ Could not fetch emails. Please check your configuration.")
        return
    
    # Interactive menu
    while True:
        print_menu()
        
        try:
            choice = input("\n🔢 Enter your choice (1-5): ").strip()
            
            if choice == "1":
                display_email_summary(emails)
            
            elif choice == "2":
                display_emails_detailed(emails)
            
            elif choice == "3":
                display_priority_emails_only(emails, "MEDIUM")
            
            elif choice == "4":
                print("\n🔄 Refreshing emails...")
                emails = fetch_latest_emails(limit=10)
                if emails:
                    print("✅ Emails refreshed successfully!")
                else:
                    print("❌ Failed to refresh emails.")
            
            elif choice == "5":
                print("\n👋 Thank you for using AI Email Manager!")
                print("📧 Stay organized and productive!")
                break
            
            else:
                print("❌ Invalid choice. Please enter 1-5.")
        
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()