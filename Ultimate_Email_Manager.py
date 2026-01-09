#!/usr/bin/env python3
"""
Ultimate AI-Powered Email Manager
Complete email management solution with AI analysis, automation, and reporting
"""

import imaplib
import smtplib
import email
import json
import csv
import os
import sys
from datetime import datetime, timedelta
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# ============================================================================
# CONFIGURATION
# ============================================================================

EMAIL = "itx.ankit.kr@gmail.com"
PASSWORD = "ctkn kjic sbjk zsgq"
IMAP_SERVER = "imap.gmail.com"
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

# ============================================================================
# CORE EMAIL FUNCTIONS
# ============================================================================

def connect_to_email():
    """Establish connection to email server"""
    try:
        mail = imaplib.IMAP4_SSL(IMAP_SERVER)
        mail.login(EMAIL, PASSWORD)
        return mail
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        return None

def fetch_emails(limit=20, days_back=7, folder="inbox"):
    """Fetch emails with filtering"""
    mail = connect_to_email()
    if not mail:
        return []
    
    try:
        mail.select(folder)
        since_date = (datetime.now() - timedelta(days=days_back)).strftime("%d-%b-%Y")
        _, data = mail.search(None, f'(SINCE "{since_date}")')
        
        email_ids = data[0].split()[-limit:] if data[0] else []
        emails = []
        
        print(f"📥 Fetching {len(email_ids)} emails...")
        
        for i, e_id in enumerate(email_ids, 1):
            print(f"   Processing {i}/{len(email_ids)}...", end='\r')
            
            _, msg_data = mail.fetch(e_id, "(RFC822)")
            msg = email.message_from_bytes(msg_data[0][1])
            
            # Extract email data
            subject = msg.get("subject", "No Subject")
            sender = msg.get("from", "Unknown Sender")
            date_str = msg.get("date", "Unknown Date")
            message_id = msg.get("Message-ID", "")
            
            # Extract body
            body = ""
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
                "message_id": message_id,
                "subject": subject,
                "sender": sender,
                "date": date_str,
                "body": body[:2000] if body else "No content",
                "folder": folder
            })
        
        mail.logout()
        print(f"\n✅ Fetched {len(emails)} emails successfully!")
        return emails
        
    except Exception as e:
        print(f"❌ Error fetching emails: {e}")
        return []

# ============================================================================
# ADVANCED AI ANALYSIS
# ============================================================================

def ultimate_ai_analysis(email_data):
    """Ultimate AI analysis with multiple scoring algorithms"""
    subject = (email_data.get("subject") or "").lower()
    body = (email_data.get("body") or "").lower()
    sender = (email_data.get("sender") or "").lower()
    
    # Initialize scoring
    priority_score = 0
    urgency_score = 0
    importance_score = 0
    sentiment_score = 0
    
    reasons = []
    tags = []
    
    # URGENCY ANALYSIS
    urgency_keywords = {
        "critical": 25, "emergency": 25, "urgent": 20, "asap": 20,
        "immediate": 18, "deadline today": 20, "time sensitive": 15,
        "action required": 15, "respond immediately": 18
    }
    
    for keyword, score in urgency_keywords.items():
        if keyword in subject or keyword in body:
            urgency_score += score
            priority_score += score
            reasons.append(f"🚨 Urgent: '{keyword}'")
            tags.append("urgent")
    
    # IMPORTANCE ANALYSIS
    importance_keywords = {
        "meeting": 10, "deadline": 12, "project": 8, "client": 10,
        "interview": 15, "presentation": 10, "review": 8, "approval": 12,
        "contract": 15, "legal": 15, "invoice": 10, "payment": 10
    }
    
    for keyword, score in importance_keywords.items():
        if keyword in subject or keyword in body:
            importance_score += score
            priority_score += score
            reasons.append(f"💼 Important: '{keyword}'")
            tags.append("work")
    
    # SENDER ANALYSIS
    sender_patterns = {
        "boss": 20, "manager": 18, "ceo": 25, "director": 20,
        "hr": 15, "admin": 10, "support": 8, "noreply": 5,
        "security": 12, "billing": 10, "legal": 15
    }
    
    for pattern, score in sender_patterns.items():
        if pattern in sender:
            importance_score += score
            priority_score += score
            reasons.append(f"👤 Sender: '{pattern}'")
            tags.append("vip" if score > 15 else "system")
    
    # SENTIMENT ANALYSIS
    positive_words = ["congratulations", "success", "approved", "accepted", "welcome", "great"]
    negative_words = ["failed", "error", "problem", "issue", "denied", "rejected", "cancelled"]
    
    for word in positive_words:
        if word in subject or word in body:
            sentiment_score += 5
            tags.append("positive")
            break
    
    for word in negative_words:
        if word in subject or word in body:
            sentiment_score -= 5
            priority_score += 8  # Problems need attention
            reasons.append(f"⚠️ Issue: '{word}'")
            tags.append("problem")
            break
    
    # PROMOTIONAL DETECTION
    promo_keywords = ["unsubscribe", "promotion", "deal", "offer", "sale", "discount", "marketing"]
    promo_penalty = 0
    
    for keyword in promo_keywords:
        if keyword in subject or keyword in body:
            promo_penalty += 5
            tags.append("promotional")
    
    priority_score -= promo_penalty
    
    # CALCULATE FINAL SCORES
    final_priority_score = max(0, priority_score)  # Don't go below 0
    
    # Determine priority level
    if final_priority_score >= 30:
        priority_level = "CRITICAL"
    elif final_priority_score >= 20:
        priority_level = "HIGH"
    elif final_priority_score >= 10:
        priority_level = "MEDIUM"
    else:
        priority_level = "LOW"
    
    # Determine sentiment
    if sentiment_score > 0:
        sentiment = "positive"
    elif sentiment_score < 0:
        sentiment = "negative"
    else:
        sentiment = "neutral"
    
    return {
        "priority_level": priority_level,
        "priority_score": final_priority_score,
        "urgency_score": urgency_score,
        "importance_score": importance_score,
        "sentiment": sentiment,
        "sentiment_score": sentiment_score,
        "reasons": reasons,
        "tags": list(set(tags)),  # Remove duplicates
        "category": categorize_email(email_data)
    }

def categorize_email(email_data):
    """Advanced email categorization"""
    subject = (email_data.get("subject") or "").lower()
    body = (email_data.get("body") or "").lower()
    sender = (email_data.get("sender") or "").lower()
    
    categories = {
        "🔒 Security & Auth": ["security", "password", "login", "verification", "2fa", "auth", "breach"],
        "💼 Work & Business": ["meeting", "project", "deadline", "client", "report", "presentation", "team"],
        "🛒 E-commerce": ["order", "shipping", "delivery", "purchase", "receipt", "invoice", "tracking"],
        "📱 Social Media": ["facebook", "twitter", "linkedin", "instagram", "notification", "friend"],
        "📰 News & Media": ["newsletter", "news", "update", "weekly", "monthly", "digest", "blog"],
        "🎯 Marketing": ["sale", "discount", "offer", "deal", "promotion", "marketing", "campaign"],
        "🏦 Financial": ["bank", "payment", "billing", "statement", "transaction", "account", "credit"],
        "👥 Personal": ["friend", "family", "personal", "birthday", "invitation", "event"],
        "💼 Job & Career": ["job", "career", "hiring", "interview", "resume", "application", "position"],
        "🎓 Education": ["course", "training", "learning", "education", "certification", "class"],
        "🏥 Health": ["health", "medical", "doctor", "appointment", "prescription", "insurance"],
        "🏠 Home & Utilities": ["utility", "electricity", "water", "gas", "rent", "mortgage", "home"]
    }
    
    for category, keywords in categories.items():
        for keyword in keywords:
            if keyword in subject or keyword in sender or keyword in body:
                return category
    
    return "📄 General"

# ============================================================================
# ADVANCED DISPLAY AND REPORTING
# ============================================================================

def display_ultimate_dashboard(emails):
    """Ultimate email dashboard with comprehensive analytics"""
    if not emails:
        print("❌ No emails to analyze")
        return
    
    print("\n" + "="*90)
    print("🚀 ULTIMATE EMAIL ANALYTICS DASHBOARD")
    print("="*90)
    
    # Analyze all emails
    analyzed_emails = []
    for email_data in emails:
        analysis = ultimate_ai_analysis(email_data)
        analyzed_emails.append((email_data, analysis))
    
    # Calculate statistics
    total_emails = len(analyzed_emails)
    priority_counts = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0}
    category_counts = {}
    sentiment_counts = {"positive": 0, "negative": 0, "neutral": 0}
    tag_counts = {}
    
    high_priority_emails = []
    problem_emails = []
    
    for email_data, analysis in analyzed_emails:
        priority_counts[analysis["priority_level"]] += 1
        category_counts[analysis["category"]] = category_counts.get(analysis["category"], 0) + 1
        sentiment_counts[analysis["sentiment"]] += 1
        
        for tag in analysis["tags"]:
            tag_counts[tag] = tag_counts.get(tag, 0) + 1
        
        if analysis["priority_level"] in ["CRITICAL", "HIGH"]:
            high_priority_emails.append((email_data, analysis))
        
        if "problem" in analysis["tags"]:
            problem_emails.append((email_data, analysis))
    
    # Display overview
    print(f"📊 OVERVIEW:")
    print(f"   📧 Total Emails: {total_emails}")
    print(f"   📅 Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"   🎯 High Priority: {priority_counts['CRITICAL'] + priority_counts['HIGH']} emails")
    print(f"   ⚠️  Problem Emails: {len(problem_emails)} emails")
    
    # Priority distribution
    print(f"\n🎯 PRIORITY DISTRIBUTION:")
    priority_icons = {"CRITICAL": "🚨", "HIGH": "🔴", "MEDIUM": "🟡", "LOW": "🟢"}
    for priority, count in priority_counts.items():
        percentage = (count / total_emails) * 100 if total_emails > 0 else 0
        bar = "█" * int(percentage / 5)  # Visual bar
        print(f"   {priority_icons[priority]} {priority:8}: {count:3} emails ({percentage:5.1f}%) {bar}")
    
    # Category analysis
    print(f"\n📂 CATEGORY BREAKDOWN:")
    sorted_categories = sorted(category_counts.items(), key=lambda x: x[1], reverse=True)
    for category, count in sorted_categories[:8]:  # Top 8 categories
        percentage = (count / total_emails) * 100 if total_emails > 0 else 0
        print(f"   {category}: {count} emails ({percentage:.1f}%)")
    
    # Sentiment analysis
    print(f"\n😊 SENTIMENT ANALYSIS:")
    sentiment_icons = {"positive": "😊", "negative": "😟", "neutral": "😐"}
    for sentiment, count in sentiment_counts.items():
        if count > 0:
            percentage = (count / total_emails) * 100 if total_emails > 0 else 0
            print(f"   {sentiment_icons[sentiment]} {sentiment.title()}: {count} emails ({percentage:.1f}%)")
    
    # Tag cloud
    print(f"\n🏷️  TOP TAGS:")
    sorted_tags = sorted(tag_counts.items(), key=lambda x: x[1], reverse=True)
    for tag, count in sorted_tags[:6]:  # Top 6 tags
        print(f"   #{tag}: {count} emails")
    
    # High priority alerts
    if high_priority_emails:
        print(f"\n🚨 HIGH PRIORITY ALERTS ({len(high_priority_emails)} emails):")
        for i, (email_data, analysis) in enumerate(high_priority_emails[:3], 1):  # Show top 3
            print(f"   {i}. {analysis['priority_level']} - {email_data['subject'][:50]}...")
            print(f"      From: {email_data['sender']}")
            if analysis['reasons']:
                print(f"      Why: {analysis['reasons'][0]}")
    
    # Problem alerts
    if problem_emails:
        print(f"\n⚠️  PROBLEM ALERTS ({len(problem_emails)} emails):")
        for i, (email_data, analysis) in enumerate(problem_emails[:2], 1):  # Show top 2
            print(f"   {i}. {email_data['subject'][:50]}...")
            print(f"      From: {email_data['sender']}")
    
    # AI Recommendations
    print(f"\n💡 AI RECOMMENDATIONS:")
    if priority_counts["CRITICAL"] > 0:
        print(f"   🚨 You have {priority_counts['CRITICAL']} CRITICAL emails - address immediately!")
    if priority_counts["HIGH"] > 3:
        print(f"   🔴 {priority_counts['HIGH']} high-priority emails need attention today")
    if tag_counts.get("promotional", 0) > total_emails * 0.3:
        print(f"   📢 Consider unsubscribing from promotional emails ({tag_counts.get('promotional', 0)} found)")
    if len(problem_emails) > 0:
        print(f"   🔧 {len(problem_emails)} emails mention problems - check for issues")
    if sentiment_counts["negative"] > sentiment_counts["positive"]:
        print(f"   😟 More negative emails than positive - might be a tough day!")

def display_detailed_analysis(emails, filter_type="all"):
    """Display detailed email analysis with filtering"""
    if not emails:
        print("❌ No emails to display")
        return
    
    print(f"\n📧 DETAILED EMAIL ANALYSIS - {filter_type.upper()}")
    print("="*80)
    
    # Analyze and filter emails
    filtered_emails = []
    for email_data in emails:
        analysis = ultimate_ai_analysis(email_data)
        
        # Apply filters
        if filter_type == "high_priority" and analysis["priority_level"] not in ["CRITICAL", "HIGH"]:
            continue
        elif filter_type == "work" and "work" not in analysis["tags"]:
            continue
        elif filter_type == "problems" and "problem" not in analysis["tags"]:
            continue
        elif filter_type == "urgent" and "urgent" not in analysis["tags"]:
            continue
        
        filtered_emails.append((email_data, analysis))
    
    if not filtered_emails:
        print(f"❌ No emails found for filter: {filter_type}")
        return
    
    # Sort by priority score
    filtered_emails.sort(key=lambda x: x[1]["priority_score"], reverse=True)
    
    for i, (email_data, analysis) in enumerate(filtered_emails, 1):
        priority_icons = {"CRITICAL": "🚨", "HIGH": "🔴", "MEDIUM": "🟡", "LOW": "🟢"}
        sentiment_icons = {"positive": "😊", "negative": "😟", "neutral": "😐"}
        
        print(f"\n📨 Email {i} - {priority_icons[analysis['priority_level']]} {analysis['priority_level']}")
        print(f"📊 Scores: Priority={analysis['priority_score']}, Urgency={analysis['urgency_score']}, Importance={analysis['importance_score']}")
        print(f"😊 Sentiment: {sentiment_icons[analysis['sentiment']]} {analysis['sentiment'].title()}")
        print(f"📂 Category: {analysis['category']}")
        if analysis['tags']:
            print(f"🏷️  Tags: {', '.join(analysis['tags'])}")
        print("-" * 60)
        print(f"📤 From: {email_data['sender']}")
        print(f"📋 Subject: {email_data['subject']}")
        print(f"📅 Date: {email_data['date']}")
        
        # Body preview
        body_preview = email_data['body'][:150].replace('\n', ' ').strip()
        if len(email_data['body']) > 150:
            body_preview += "..."
        print(f"📄 Preview: {body_preview}")
        
        # AI reasoning
        if analysis['reasons']:
            print(f"🤖 AI Analysis: {', '.join(analysis['reasons'][:3])}")
        
        print("-" * 60)

def export_ultimate_report(emails, format="json"):
    """Export comprehensive email report"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Analyze all emails
    report_data = {
        "report_metadata": {
            "generated_at": datetime.now().isoformat(),
            "total_emails": len(emails),
            "analysis_version": "Ultimate AI v1.0"
        },
        "emails": [],
        "summary": {
            "priority_distribution": {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0},
            "category_distribution": {},
            "sentiment_distribution": {"positive": 0, "negative": 0, "neutral": 0},
            "tag_distribution": {}
        }
    }
    
    for email_data in emails:
        analysis = ultimate_ai_analysis(email_data)
        
        # Update summary statistics
        report_data["summary"]["priority_distribution"][analysis["priority_level"]] += 1
        report_data["summary"]["sentiment_distribution"][analysis["sentiment"]] += 1
        
        category = analysis["category"]
        report_data["summary"]["category_distribution"][category] = \
            report_data["summary"]["category_distribution"].get(category, 0) + 1
        
        for tag in analysis["tags"]:
            report_data["summary"]["tag_distribution"][tag] = \
                report_data["summary"]["tag_distribution"].get(tag, 0) + 1
        
        # Add email to report
        email_report = {
            "id": email_data["id"],
            "subject": email_data["subject"],
            "sender": email_data["sender"],
            "date": email_data["date"],
            "analysis": analysis,
            "body_preview": email_data["body"][:300]
        }
        report_data["emails"].append(email_report)
    
    # Export based on format
    if format.lower() == "json":
        filename = f"ultimate_email_report_{timestamp}.json"
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(report_data, f, indent=2, ensure_ascii=False)
    
    elif format.lower() == "csv":
        filename = f"ultimate_email_report_{timestamp}.csv"
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow([
                "Subject", "Sender", "Date", "Priority", "Priority_Score", 
                "Category", "Sentiment", "Tags", "Reasons", "Body_Preview"
            ])
            
            for email_report in report_data["emails"]:
                analysis = email_report["analysis"]
                writer.writerow([
                    email_report["subject"],
                    email_report["sender"],
                    email_report["date"],
                    analysis["priority_level"],
                    analysis["priority_score"],
                    analysis["category"],
                    analysis["sentiment"],
                    "; ".join(analysis["tags"]),
                    "; ".join(analysis["reasons"]),
                    email_report["body_preview"]
                ])
    
    print(f"📊 Ultimate report exported to: {filename}")
    return filename

# ============================================================================
# MAIN ULTIMATE PROGRAM
# ============================================================================

def print_ultimate_menu():
    """Print ultimate menu options"""
    print("\n🚀 ULTIMATE EMAIL MANAGER:")
    print("1. 📊 Ultimate Dashboard")
    print("2. 📧 All Emails (Detailed)")
    print("3. 🚨 High Priority Only")
    print("4. 💼 Work Emails")
    print("5. ⚠️  Problem Emails")
    print("6. 🚨 Urgent Emails")
    print("7. 📊 Export Ultimate Report (JSON)")
    print("8. 📊 Export Ultimate Report (CSV)")
    print("9. 🤖 Email Automation")
    print("10. 🔄 Refresh Emails")
    print("11. ⚙️  Settings")
    print("12. ❌ Exit")

def main():
    """Ultimate main function"""
    print("="*90)
    print("🚀 ULTIMATE AI-POWERED EMAIL MANAGER")
    print("   Advanced AI Analysis | Smart Automation | Comprehensive Reporting")
    print("="*90)
    
    # Check configuration
    if EMAIL == "your_email@gmail.com" or not EMAIL or not PASSWORD:
        print("\n❌ Please configure your email credentials")
        return
    
    # Initial email fetch
    print("🔄 Loading your emails...")
    emails = fetch_emails(limit=25, days_back=7)
    
    if not emails:
        print("\n❌ Could not fetch emails. Please check your configuration.")
        return
    
    # Interactive menu
    while True:
        print_ultimate_menu()
        
        try:
            choice = input("\n🔢 Enter your choice (1-12): ").strip()
            
            if choice == "1":
                display_ultimate_dashboard(emails)
            
            elif choice == "2":
                display_detailed_analysis(emails, "all")
            
            elif choice == "3":
                display_detailed_analysis(emails, "high_priority")
            
            elif choice == "4":
                display_detailed_analysis(emails, "work")
            
            elif choice == "5":
                display_detailed_analysis(emails, "problems")
            
            elif choice == "6":
                display_detailed_analysis(emails, "urgent")
            
            elif choice == "7":
                export_ultimate_report(emails, "json")
            
            elif choice == "8":
                export_ultimate_report(emails, "csv")
            
            elif choice == "9":
                print("🤖 Email Automation features:")
                print("1. Auto-reply setup")
                print("2. Email forwarding")
                print("3. Bulk operations")
                print("💡 Run Email_Automation_Tools.py for full automation features!")
            
            elif choice == "10":
                print("\n🔄 Refreshing emails...")
                emails = fetch_emails(limit=25, days_back=7)
                if emails:
                    print("✅ Emails refreshed successfully!")
                else:
                    print("❌ Failed to refresh emails.")
            
            elif choice == "11":
                print("\n⚙️  ULTIMATE EMAIL MANAGER SETTINGS:")
                print(f"📧 Email: {EMAIL}")
                print(f"🌐 IMAP Server: {IMAP_SERVER}")
                print(f"📊 Current Analysis: Ultimate AI v1.0")
                print("💡 To change settings, edit the configuration section")
            
            elif choice == "12":
                print("\n🚀 Thank you for using Ultimate AI Email Manager!")
                print("📧 Stay productive and organized!")
                break
            
            else:
                print("❌ Invalid choice. Please enter 1-12.")
        
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()