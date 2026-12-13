import re

# 10 Sample Emails - Direct ga code lone pettesam, CSV avasaram ledu
emails = [
    {"id": 1, "subject": "Workshop Tomorrow - Python Basics", "body": "Hi, Reminder for Python workshop tomorrow at 10 AM in Lab 3. Please bring your laptop. Thanks, College Team"},
    {"id": 2, "subject": "Order Shipped - Book Store", "body": "Hi, Your book order has been shipped. Tracking ID 12345. You can track it here: https://myshop.com/track/12345 Thank you!"},
    {"id": 3, "subject": "Weekend Meetup Plan", "body": "Hi, Are you free on Sunday? Let's meet for coffee at 4 PM. Let me know. - Priya"},
    {"id": 4, "subject": "Bank Statement Ready - Action Required", "body": "Dear Customer, Your monthly statement is ready. Please login immediately to view your account. Click here: https://mybank.com/statement - Bank Team"},
    {"id": 5, "subject": "Internship Update", "body": "Hi, Your internship application is under review. We will update you next week. No action needed. Regards, HR Team"},
    {"id": 6, "subject": "URGENT - Account Suspended - Verify Now", "body": "URGENT! Your account has been suspended immediately. To unlock, send your password and OTP now. Click: http://paypa1.com/verify"},
    {"id": 7, "subject": "Your OTP Expired - Claim Now", "body": "Dear User, Your OTP will expire immediately. Share your OTP and bank details to claim. Click here: https://bit.ly/claim-prize-123"},
    {"id": 8, "subject": "Bank Alert - Verify Bank Details", "body": "Attention! Your bank account is blocked. Send your bank details and password to unblock. Verify here: http://192.168.1.50/login"},
    {"id": 9, "subject": "You Won Prize - Download Attachment", "body": "Congratulations! You won 50000 prize. Download attachment immediately to claim. Open file prize.exe to get your prize money."},
    {"id": 10, "subject": "Password Reset - Amazon Security", "body": "URGENT! Your Amazon account will be closed. Reset your password immediately. Click: https://amzon-secure.com/reset"},
]

URGENT_WORDS = ["urgent", "immediately", "account suspended", "blocked", "expire", "verify now", "action required"]
SENSITIVE_WORDS = ["password", "otp", "bank details", "pin"]
SHORTENERS = ["bit.ly", "tinyurl.com", "goo.gl", "t.co"]

def analyze_email(subject, body):
    text = (subject + " " + body).lower()
    reasons = []
    score = 0

    for word in URGENT_WORDS:
        if word in text:
            reasons.append(f"Urgent word: '{word}'")
            score += 2

    for word in SENSITIVE_WORDS:
        if word in text:
            reasons.append(f"Asks for: '{word}'")
            score += 3

    if ".exe" in text or "attachment" in text or "download" in text:
        reasons.append("Suspicious attachment / download")
        score += 2

    links = re.findall(r'https?://[^\s\",]+', body.lower())
    for link in links:
        if any(s in link for s in SHORTENERS):
            reasons.append(f"Shortened link: {link}")
            score += 2
        if re.search(r'https?://\d+\.\d+\.\d+\.\d+', link):
            reasons.append(f"Raw IP link: {link}")
            score += 3
        if "paypa1" in link or "amzon" in link:
            reasons.append(f"Brand imitation link: {link}")
            score += 3

    if score >= 6:
        label = "High"
    elif score >= 3:
        label = "Medium"
    else:
        label = "Low"

    return score, label, reasons

print("="*60)
print("EMAIL RISK ANALYZER - RESULTS")
print("="*60)

for row in emails:
    score, label, reasons = analyze_email(row['subject'], row['body'])
    print(f"\nEmail {row['id']}: {row['subject']}")
    print(f"Risk Score: {score} | Label: {label}")
    print(f"Reasons: {', '.join(reasons) if reasons else 'No warning signs'}")


    
        
