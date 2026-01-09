#!/usr/bin/env python3
"""
Enhanced AI-Powered Email Attention Manager
Advanced features: Export reports, Email filtering, Smart notifications, Bulk actions
"""

import imaplib
import email
import sys
import json
import csv
from datetime import datetime, timedelta
import os

# ============================================================================
# CONFIGURATION SECTION
# ============================================================================

EMAIL = "itx.ankit.kr@gmail.com"
PASSWORD = "ctkn kjic sbjk zsgq"
IMAP_SERVER = "imap.gmail.com"

# ============================================================================
# ENHANCED EMAIL FETCHING WITH FILTERS
# ============================================================================

def fetch_emails_with_filter(limit=10, days_back=7, folder="inbox"):
    """
    Fetch emails with advanced filtering options
    
    Args:
        limit (int): Number of emails to fetch
        days_back (int): How many days back to search
        folder (str): Email folder to search in
    
    Returns:
        list: Filtered email list
    """
    try:
        print(f"📧 Connecting to {IMAP_SERVER}...")
        
        mail = imaplib.IMAP4_SSL(IMAP_SERVER)
        mail.login(EMAIL, PASSWORD)
        mail.select(folder)

        # Calculate date filter
        since_date = (datetime.now() - timedelta(days=days_back)).strftime("%d-%b-%Y")
        
        # Search with date filter
        _, data = mail.search(None, f'(SINCE "{since_date}")')
        email_ids = data[0].split()[-limit:] if data[0] else []

        emails = []
        print(f"📥 Fetching {len(email_ids)} emails from last {days_back} days...")
        
        for i, e_id in enumerate(email_ids, 1):
            print(f"   Processing email {i}/{len(email_ids)}...", end='\r')
            
            _, msg_data = mail.fetch(e_id, "(RFC822)")
            msg = email.message_from_bytes(msg_data[0][1])

            # Extract email data
            subject = msg.get("subject", "No Subject")
            sender = msg.get("from", "Unknown Sender")
            date_str = msg.get("date", "Unknown Date")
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
                "date": date_str,
                "body": body[:2000] if body else "No content",
                "folder": folder
            })

        mail.logout()
        print(f"\n✅ Successfully fetched {len(emails)} emails!")
        return emails
    
    except Exception as e:
        print(f"❌ Error fetching emails: {e}")
        return []

# ============================================================================
# ENHANCED AI ANALYSIS WITH SENTIMENT
# ============================================================================

def enhanced_priority_analysis(email_data):
    """Enhanced priority analysis with sentiment detection"""
    priority_score = 0
    reasons = []
    sentiment = "neutral"
    
    subject = (email_data.get("subject") or "").lower()
    body = (email_data.get("body") or "").lower()
    sender = (email_data.get("sender") or "").lower()
    
    # CRITICAL PRIORITY KEYWORDS (+20 points)
    critical_keywords = [
        "urgent", "asap", "emergency", "critical", "immediate", 
        "action required", "deadline today", "time sensitive",
        "security breach", "account suspended", "payment failed"
    ]
    
    for keyword in critical_keywords:
        if keyword in subject or keyword in body:
            priority_score += 20
            reasons.append(f"🚨 Critical: '{keyword}'")
            sentiment = "urgent"
    
    # HIGH PRIORITY KEYWORDS (+15 points)
    high_priority_keywords = [
        "meeting today", "deadline", "interview", "approval needed",
        "review required", "sign", "contract", "legal"
    ]
    
    for keyword in high_priority_keywords:
        if keyword in subject or keyword in body:
            priority_score += 15
            reasons.append(f"🔴 High importance: '{keyword}'")
    
    # WORK-RELATED KEYWORDS (+8 points)
    work_keywords = [
        "meeting", "project", "report", "client", "presentation",
        "conference", "team", "manager", "boss", "colleague"
    ]
    
    for keyword in work_keywords:
        if keyword in subject or keyword in body:
            priority_score += 8
            reasons.append(f"💼 Work-related: '{keyword}'")
    
    # SENDER IMPORTANCE (+10 points)
    important_domains = ["company.com", "work.com", "corp.com"]  # Add your work domains
    vip_senders = ["boss", "ceo", "manager", "director", "hr"]
    
    for domain in important_domains:
        if domain in sender:
            priority_score += 10
            reasons.append(f"🏢 Work domain: {domain}")
    
    for vip in vip_senders:
        if vip in sender:
            priority_score += 15
            reasons.append(f"👤 VIP sender: {vip}")
    
    # SYSTEM/SERVICE EMAILS (+5 points)
    system_senders = ["noreply", "support", "security", "billing", "admin"]
    for sys_sender in system_senders:
        if sys_sender in sender:
            priority_score += 5
            reasons.append(f"🔧 System email: {sys_sender}")
    
    # NEGATIVE PRIORITY (promotional content)
    promo_keywords = [
        "unsubscribe", "promotion", "deal", "offer", "sale", 
        "discount", "marketing", "newsletter", "advertisement"
    ]
    
    for keyword in promo_keywords:
        if keyword in subject or keyword in body:
            priority_score -= 5
            reasons.append(f"📢 Promotional: '{keyword}'")
            sentiment = "promotional"
    
    # POSITIVE SENTIMENT DETECTION
    positive_keywords = ["congratulations", "success", "approved", "accepted", "welcome"]
    for keyword in positive_keywords:
        if keyword in subject or keyword in body:
            sentiment = "positive"
            break
    
    # NEGATIVE SENTIMENT DETECTION
    negative_keywords = ["failed", "error", "problem", "issue", "denied", "rejected"]
    for keyword in negative_keywords:
        if keyword in subject or keyword in body:
            sentiment = "negative"
            priority_score += 5  # Problems need attention
            reasons.append(f"⚠️ Issue detected: '{keyword}'")
            break
    
    # Determine final priority level
    if priority_score >= 25:
        return "CRITICAL", priority_score, reasons, sentiment
    elif priority_score >= 15:
        return "HIGH", priority_score, reasons, sentiment
    elif priority_score >= 8:
        return "MEDIUM", priority_score, reasons, sentiment
    else:
        return "LOW", priority_score, reasons, sentiment

def smart_categorization(email_data):
    """Enhanced email categorization with subcategories"""
    subject = (email_data.get("subject") or "").lower()
    body = (email_data.get("body") or "").lower()
    sender = (email_data.get("sender") or "").lower()
    
    # Enhanced categories with subcategories
    categories = {
        "🔒 Security": {
            "keywords": ["security", "password", "login", "verification", "2fa", "suspicious", "breach"],
            "subcategories": ["Authentication", "Alerts", "Verification"]
        },
        "💼 Work": {
            "keywords": ["meeting", "project", "deadline", "client", "report", "presentation", "team"],
            "subcategories": ["Meetings", "Projects", "Reports", "Communications"]
        },
        "🛒 E-commerce": {
            "keywords": ["order", "shipping", "delivery", "purchase", "receipt", "invoice", "payment"],
            "subcategories": ["Orders", "Shipping", "Payments", "Returns"]
        },
        "📱 Social Media": {
            "keywords": ["facebook", "twitter", "linkedin", "instagram", "notification", "friend"],
            "subcategories": ["Notifications", "Messages", "Updates"]
        },
        "📰 News & Updates": {
            "keywords": ["newsletter", "news", "update", "weekly", "monthly", "digest", "blog"],
            "subcategories": ["Newsletters", "News", "Product Updates"]
        },
        "🎯 Marketing": {
            "keywords": ["sale", "discount", "offer", "deal", "promotion", "marketing", "campaign"],
            "subcategories": ["Promotions", "Sales", "Campaigns"]
        },
        "🏦 Financial": {
            "keywords": ["bank", "payment", "billing", "statement", "transaction", "account", "credit"],
            "subcategories": ["Banking", "Payments", "Statements", "Alerts"]
        },
        "👥 Personal": {
            "keywords": ["friend", "family", "personal", "birthday", "invitation", "event"],
            "subcategories": ["Friends", "Family", "Events", "Invitations"]
        },
        "💼 Job Search": {
            "keywords": ["job", "career", "hiring", "interview", "resume", "application", "position"],
            "subcategories": ["Job Alerts", "Applications", "Interviews"]
        }
    }
    
    # Check each category
    for category, data in categories.items():
        for keyword in data["keywords"]:
            if keyword in subject or keyword in sender or keyword in body:
                return category
    
    return "📄 General"

# ============================================================================
# EXPORT AND REPORTING FUNCTIONS
# ============================================================================

def export_email_report(emails, format="json"):
    """Export email analysis to file"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Analyze all emails
    analyzed_emails = []
    for email_data in emails:
        priority, score, reasons, sentiment = enhanced_priority_analysis(email_data)
        category = smart_categorization(email_data)
        
        analyzed_emails.append({
            "subject": email_data["subject"],
            "sender": email_data["sender"],
            "date": email_data["date"],
            "priority": priority,
            "priority_score": score,
            "category": category,
            "sentiment": sentiment,
            "reasons": reasons,
            "body_preview": email_data["body"][:200]
        })
    
    if format.lower() == "json":
        filename = f"email_report_{timestamp}.json"
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump({
                "report_date": datetime.now().isoformat(),
                "total_emails": len(analyzed_emails),
                "emails": analyzed_emails
            }, f, indent=2, ensure_ascii=False)
    
    elif format.lower() == "csv":
        filename = f"email_report_{timestamp}.csv"
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["Subject", "Sender", "Date", "Priority", "Score", "Category", "Sentiment", "Reasons"])
            for email in analyzed_emails:
                writer.writerow([
                    email["subject"], email["sender"], email["date"],
                    email["priority"], email["priority_score"], email["category"],
                    email["sentiment"], "; ".join(email["reasons"])
                ])
    
    print(f"📊 Report exported to: {filename}")
    return filename

def generate_analytics_dashboard(emails):
    """Generate analytics dashboard"""
    if not emails:
        return
    
    # Analyze all emails
    priorities = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0}
    categories = {}
    sentiments = {"positive": 0, "negative": 0, "neutral": 0, "urgent": 0, "promotional": 0}
    hourly_distribution = {}
    
    for email_data in emails:
        priority, score, reasons, sentiment = enhanced_priority_analysis(email_data)
        category = smart_categorization(email_data)
        
        priorities[priority] += 1
        categories[category] = categories.get(category, 0) + 1
        sentiments[sentiment] += 1
        
        # Extract hour from date for distribution analysis
        try:
            # This is a simplified hour extraction - in real implementation you'd parse the date properly
            hour = datetime.now().hour  # Placeholder
            hourly_distribution[hour] = hourly_distribution.get(hour, 0) + 1
        except:
            pass
    
    print("\n" + "="*80)
    print("📊 ADVANCED EMAIL ANALYTICS DASHBOARD")
    print("="*80)
    
    print(f"📧 Total Emails Analyzed: {len(emails)}")
    print(f"📅 Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    print("\n🎯 PRIORITY BREAKDOWN:")
    priority_icons = {"CRITICAL": "🚨", "HIGH": "🔴", "MEDIUM": "🟡", "LOW": "🟢"}
    for priority, count in priorities.items():
        percentage = (count / len(emails)) * 100 if emails else 0
        print(f"   {priority_icons[priority]} {priority}: {count} emails ({percentage:.1f}%)")
    
    print("\n📂 CATEGORY ANALYSIS:")
    for category, count in sorted(categories.items(), key=lambda x: x[1], reverse=True):
        percentage = (count / len(emails)) * 100 if emails else 0
        print(f"   {category}: {count} emails ({percentage:.1f}%)")
    
    print("\n😊 SENTIMENT ANALYSIS:")
    sentiment_icons = {"positive": "😊", "negative": "😟", "neutral": "😐", "urgent": "😰", "promotional": "📢"}
    for sentiment, count in sentiments.items():
        if count > 0:
            percentage = (count / len(emails)) * 100 if emails else 0
            print(f"   {sentiment_icons[sentiment]} {sentiment.title()}: {count} emails ({percentage:.1f}%)")
    
    # Recommendations
    print("\n💡 AI RECOMMENDATIONS:")
    high_priority_count = priorities["CRITICAL"] + priorities["HIGH"]
    if high_priority_count > 5:
        print("   ⚠️  You have many high-priority emails - consider addressing them first")
    if categories.get("🎯 Marketing", 0) > len(emails) * 0.3:
        print("   📢 Consider unsubscribing from promotional emails to reduce clutter")
    if sentiments["negative"] > 2:
        print("   🔧 You have several problem-related emails that may need immediate attention")

# ============================================================================
# ENHANCED DISPLAY FUNCTIONS
# ============================================================================

def display_filtered_emails(emails, filter_type="all"):
    """Display emails with advanced filtering"""
    print(f"\n📧 FILTERED EMAIL VIEW: {filter_type.upper()}")
    print("="*70)
    
    if not emails:
        print("❌ No emails found matching the filter.")
        return
    
    filtered_emails = []
    
    for email_data in emails:
        priority, score, reasons, sentiment = enhanced_priority_analysis(email_data)
        category = smart_categorization(email_data)
        
        # Apply filters
        if filter_type == "high_priority" and priority not in ["CRITICAL", "HIGH"]:
            continue
        elif filter_type == "work" and "💼 Work" not in category:
            continue
        elif filter_type == "security" and "🔒 Security" not in category:
            continue
        elif filter_type == "today":
            # Simplified - in real implementation, parse date properly
            continue
        
        filtered_emails.append((email_data, priority, score, reasons, sentiment, category))
    
    if not filtered_emails:
        print(f"❌ No emails found for filter: {filter_type}")
        return
    
    # Sort by priority score
    filtered_emails.sort(key=lambda x: x[2], reverse=True)
    
    for i, (email_data, priority, score, reasons, sentiment, category) in enumerate(filtered_emails, 1):
        priority_icons = {"CRITICAL": "🚨", "HIGH": "🔴", "MEDIUM": "🟡", "LOW": "🟢"}
        sentiment_icons = {"positive": "😊", "negative": "😟", "neutral": "😐", "urgent": "😰", "promotional": "📢"}
        
        print(f"\n📨 Email {i} - {priority_icons[priority]} {priority} | {sentiment_icons.get(sentiment, '😐')} {sentiment.title()}")
        print(f"📂 {category} | Score: {score}")
        print("-" * 50)
        print(f"📤 From: {email_data['sender']}")
        print(f"📋 Subject: {email_data['subject']}")
        print(f"📅 Date: {email_data['date']}")
        
        body_preview = email_data['body'][:120].replace('\n', ' ').strip()
        if len(email_data['body']) > 120:
            body_preview += "..."
        print(f"📄 Preview: {body_preview}")
        
        if reasons:
            print(f"🤖 AI Analysis: {', '.join(reasons[:2])}")
        print("-" * 50)

# ============================================================================
# ENHANCED MAIN PROGRAM
# ============================================================================

def print_enhanced_menu():
    """Print enhanced menu options"""
    print("\n📋 ENHANCED EMAIL MANAGER OPTIONS:")
    print("1. 📊 Analytics Dashboard")
    print("2. 📧 All Emails (Detailed)")
    print("3. 🎯 High Priority Only")
    print("4. 💼 Work Emails Only")
    print("5. 🔒 Security Alerts Only")
    print("6. 📊 Export Report (JSON)")
    print("7. 📊 Export Report (CSV)")
    print("8. 🔄 Refresh Emails")
    print("9. ⚙️  Settings")
    print("10. ❌ Exit")

def main():
    """Enhanced main function"""
    print("="*80)
    print("🚀 ENHANCED AI-POWERED EMAIL ATTENTION MANAGER")
    print("   Advanced Analytics | Smart Filtering | Export Reports")
    print("="*80)
    
    # Check configuration
    if EMAIL == "your_email@gmail.com" or not EMAIL or not PASSWORD:
        print("\n❌ Please configure your email credentials")
        return
    
    # Initial email fetch
    emails = fetch_emails_with_filter(limit=15, days_back=7)
    
    if not emails:
        print("\n❌ Could not fetch emails. Please check your configuration.")
        return
    
    # Interactive menu
    while True:
        print_enhanced_menu()
        
        try:
            choice = input("\n🔢 Enter your choice (1-10): ").strip()
            
            if choice == "1":
                generate_analytics_dashboard(emails)
            
            elif choice == "2":
                display_filtered_emails(emails, "all")
            
            elif choice == "3":
                display_filtered_emails(emails, "high_priority")
            
            elif choice == "4":
                display_filtered_emails(emails, "work")
            
            elif choice == "5":
                display_filtered_emails(emails, "security")
            
            elif choice == "6":
                export_email_report(emails, "json")
            
            elif choice == "7":
                export_email_report(emails, "csv")
            
            elif choice == "8":
                print("\n🔄 Refreshing emails...")
                emails = fetch_emails_with_filter(limit=15, days_back=7)
                if emails:
                    print("✅ Emails refreshed successfully!")
                else:
                    print("❌ Failed to refresh emails.")
            
            elif choice == "9":
                print("\n⚙️  SETTINGS:")
                print("Current configuration:")
                print(f"📧 Email: {EMAIL}")
                print(f"🌐 Server: {IMAP_SERVER}")
                print("💡 To change settings, edit the configuration section in this file")
            
            elif choice == "10":
                print("\n👋 Thank you for using Enhanced AI Email Manager!")
                print("📧 Stay organized and productive!")
                break
            
            else:
                print("❌ Invalid choice. Please enter 1-10.")
        
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()