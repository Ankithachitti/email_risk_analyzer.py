#  Email Risk Analyzer

> A Python tool that detects phishing emails and explains *why* an email is risky.

Phishing emails trick users by creating urgency and asking for sensitive information.
This project analyzes an email's content and links, assigns a **Risk Score**, and classifies it as **Low / Medium / High** risk.

Built as **Task 3** of my Cyber Security Internship.

---

##  What Does This Project Do?

1.  Reads 10 sample emails (5 Safe, 5 Suspicious)
2.  Checks each email for common phishing warning signs
3.  Extracts all links using Regex and checks if they are dangerous
4.  Gives a Risk Score + Label + Clear Reasons for every email

No real personal data is used. All sample emails are fictional and created for learning purposes.

---

## 🛠️ How It Works

### Step 1: Content Analysis
The program converts the email Subject + Body to lowercase and checks for warning signs.

### Step 2: Link Analysis with Regex
All links are extracted using Regex:
`https?://[^\s\",]+`

Each link is then checked for:
- Is it a shortened link? (e.g., bit.ly)
- Is it a raw IP address? (e.g., http://192.168.1.50)
- Is it imitating a famous brand? (e.g., paypa1.com instead of paypal.com, amzon.com instead of amazon.com)

### Step 3: Risk Scoring

| Rule | What It Checks | Score |
| :--- | :--- | :--- |
| Urgent Language | `urgent`, `immediately`, `account suspended`, `blocked`, `expire` | +2 per word |
| Sensitive Data Request | Asks for `password`, `OTP`, `bank details`, `PIN` | +3 per word |
| Suspicious Attachment | Contains `.exe`, `attachment`, `download` | +2 |
| Shortened Link | `bit.ly`, `tinyurl.com`, `goo.gl`, `t.co` | +2 |
| Raw IP Link | Link like `http://192.168.1.50/login` | +3 |
| Brand Imitation | `paypa1.com`, `amzon.com` | +3 |

### Step 4: Risk Label

| Total Score | Label | Meaning |
| :--- | :--- | :--- |
| 0 - 2 | 🟢 Low | Safe - No major warning signs |
| 3 - 5 | 🟡 Medium | Be Careful - Some warning signs |
| 6+ | 🔴 High | Phishing - Do NOT click or share data |

> **Design Rule:** Every email marked as **High** must have at least 2 separate reasons. This avoids flagging an email as dangerous based on a single word.

---

## 📂 Project Structure
