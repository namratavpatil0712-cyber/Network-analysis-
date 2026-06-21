# 👥 FRAUD DETECTION SYSTEM - USER GUIDE

## Understanding the Results

### What Each Status Means

#### ✅ **Likely Safe** (0-20 points)
```
🎯 What it means:
  • Domain is in our trusted database
  • No fraudulent indicators detected
  • Safe to use

⚠️ When you see this:
  • Official websites (amazon.com, google.com, etc.)
  • Verified company domains
  
📋 What to do:
  • Standard security practices recommended
  • Use password manager for passwords
  • Enable 2-factor authentication
```

#### ⚠️ **Unknown Website** (21-50 points, unknown domain)
```
🎯 What it means:
  • Domain is NOT in our trusted database
  • Cannot verify its legitimacy
  • Requires caution

⚠️ When you see this:
  • New or lesser-known websites
  • Small business websites
  • International domains not in database

📋 What to do:
  • Verify domain authenticity independently
  • Check for official website in Google
  • Look for security badges (SSL, Trust badges)
  • Call official support to confirm URL
  • Do NOT share sensitive data
```

#### ⚠️ **Unknown / Suspicious** (21-50 points, mixed signals)
```
🎯 What it means:
  • Some risk indicators detected
  • Domain legitimacy unclear
  • Could be phishing or scam

⚠️ When you see this:
  • Random-looking domains (ancjkfmlsd.com)
  • Suspicious TLDs (.site, .xyz, .top)
  • Domains with too many hyphens
  • Multiple phishing keywords detected

📋 What to do:
  • Do NOT enter credentials
  • Do NOT enter credit card information
  • Do NOT click suspicious links
  • Contact official support using known number
  • Report to cybercrime authorities if spam
```

#### 🚨 **Fraudulent Website** (51-100 points)
```
🎯 What it means:
  • HIGH RISK - Likely phishing/scam
  • Multiple fraud indicators detected
  • DO NOT USE THIS WEBSITE

⚠️ When you see this:
  • Brand impersonation (paytm-login.site)
  • Combination of multiple risk factors
  • Clear phishing indicators

📋 What to do:
  • ❌ DO NOT enter credentials
  • ❌ DO NOT enter OTP or 2FA codes
  • ❌ DO NOT share personal information
  • ❌ DO NOT make financial transactions
  • ✅ Report to cybercrime authority
  • ✅ Delete any emails/links from this site
  • ✅ Use official website from bookmarks
```

---

## How Fraud Score Works

### Fraud Score Breakdown

```
FRAUDULENT WEBSITE EXAMPLE: paytm-secure-login.xyz
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Rule 0: Unknown Domain              → +0  (flagged as unknown)
Rule 1: Brand Impersonation         → +50 (has "paytm" + suspicious TLD)
Rule 2: Random Characters           → +0
Rule 3: Suspicious TLD (.xyz)       → +20 (high-risk TLD)
Rule 4: Phishing Keywords           → +16 (+8 each for "secure", "login")
Rule 5: Excessive Hyphens           → +10 (+5 each for 2 hyphens)
─────────────────────────────────────────
TOTAL FRAUD SCORE:                  96/100 ← CRITICAL RISK ⚠️
```

### Real Examples

#### Example 1: FRAUDULENT ❌
```
amazon-offer.xyz

Detected Issues:
  🚨 Brand Impersonation (has "amazon")
  ⚠️ Not in trusted database (not amazon.com)
  ⚠️ Suspicious TLD (.xyz)
  🔍 Phishing keyword: "offer"
  
Score: 78/100 → 🚨 FRAUDULENT WEBSITE
Risk: HIGH

Action: DO NOT VISIT
```

#### Example 2: SUSPICIOUS ⚠️
```
ancjkfmlsd.com

Detected Issues:
  🔀 Random characters (looks randomly generated)
  ⚠️ Not in trusted database
  
Score: 30/100 → ⚠️ UNKNOWN / SUSPICIOUS
Risk: MEDIUM

Action: Exercise caution, verify independently
```

#### Example 3: SAFE ✅
```
amazon.com

Detected Issues:
  ✅ In trusted database (official Amazon)
  ✅ No fraudulent indicators
  
Score: 0/100 → ✅ LIKELY SAFE
Risk: LOW

Action: Standard security practices
```

#### Example 4: UNKNOWN ⚠️
```
random-domain.net

Detected Issues:
  ⚠️ Not in trusted database
  (No other risk indicators)
  
Score: 0/100 → ⚠️ UNKNOWN WEBSITE
Risk: MEDIUM

Action: Cannot verify, be cautious, verify independently
```

---

## What Fraud Detection Checks

### 8 Detection Rules

1. **Trusted Domain Check**
   - Is this domain in our verified database?
   - Only 35+ official domains pass

2. **Brand Impersonation**
   - Does it use brand names but isn't official?
   - Example: amazon-login.site (not amazon.com)

3. **Random-Looking Domains**
   - Does the domain look randomly generated?
   - Example: ancjkfmlsd.com, xkqwejzn.net

4. **Suspicious TLDs**
   - Does it use high-risk extensions?
   - Example: .site, .xyz, .top, .click, .shop

5. **Phishing Keywords**
   - Does it contain scam words?
   - Examples: login, verify, update, reward, claim, otp

6. **Excessive Hyphens**
   - Does it have multiple hyphens?
   - Example: amazon-login-secure-verify.site

7. **Domain Length**
   - Is the domain unusually long?
   - Example: thisistoolongandreallysuspiciousdomain.com

8. **Domain Age**
   - Is it a newly registered domain?
   - Very new domains are often phishing (NOT YET ACTIVE)

---

## Confidence Score Explained

```
Confidence: 50-99%

What it means:
  • How certain we are about the classification
  • Based on number of detected risks
  • Higher = more certain

Examples:
  ✅ amazon.com      → Confidence 50% (no risks, but trusted)
  🚨 paytm-fake.xyz  → Confidence 99% (multiple risks detected)
  ⚠️ unknown.com     → Confidence 60% (one risk detected)
```

---

## Common Scenarios

### Scenario 1: Official Bank Website
```
sbi.co.in

✅ What happens:
  • Found in trusted database
  • Fraud Score: 0/100
  • Status: LIKELY SAFE
  • Action: Use normally, enable 2FA

✅ Why it's safe:
  • Official SBI domain
  • No risk indicators
  • Verified in our database
```

### Scenario 2: Fake Bank Website
```
sbi-verify.site

🚨 What happens:
  • Not in trusted database
  • Brand impersonation detected (sbi + suspicious TLD)
  • Phishing keywords detected (verify)
  • Fraud Score: 78/100
  • Status: FRAUDULENT WEBSITE
  • Action: DO NOT USE

⚠️ Why it's dangerous:
  • Pretends to be SBI
  • Uses .site (high-risk TLD)
  • Has "verify" keyword (phishing tactic)
  • Multiple fraud indicators
```

### Scenario 3: Unknown Small Business
```
local-shop-xyz.com

⚠️ What happens:
  • Not in trusted database
  • Fraud Score: 0-10/100
  • Status: UNKNOWN WEBSITE or LIKELY SAFE
  • Action: Exercise caution, verify

ℹ️ Why it's unknown:
  • Not a major company
  • Not in our trusted database
  • May be legitimate but unverified
  • Use with caution for transactions
```

---

## Safety Tips

### ✅ DO:
- [ ] Always check the fraud detection result
- [ ] Look for HTTPS (🔒 lock icon in browser)
- [ ] Verify suspicious domains independently
- [ ] Call official support using known numbers
- [ ] Check bank statements regularly
- [ ] Enable 2-factor authentication
- [ ] Use password managers
- [ ] Report suspicious websites

### ❌ DON'T:
- [ ] Click links from unknown emails/SMS
- [ ] Trust domains that look similar to famous brands
- [ ] Enter passwords on suspicious websites
- [ ] Share OTP or 2FA codes
- [ ] Trust random popups asking for credentials
- [ ] Download files from suspicious links
- [ ] Use public WiFi for banking
- [ ] Ignore fraud warnings

---

## When to Be Extra Careful

### 🚩 Red Flags:
1. Domain similar to famous brand but slight difference
   - amazon-login.site (not amazon.com)
   - flipkart-offer.xyz (not flipkart.com)

2. Urgent requests for verification
   - "Verify your account immediately"
   - "Confirm your identity"
   - "Unusual activity detected"

3. Suspicious TLDs
   - .site, .xyz, .top, .click, .win, .shop

4. Grammar/spelling errors
   - Official websites don't have typos

5. No company information
   - No "About Us" page
   - No contact information
   - No privacy policy

---

## FAQ

**Q: What does "Unknown Website" mean?**
A: The domain isn't in our trusted database, but it has no fraud indicators. Be cautious but it may be legitimate. Verify independently.

**Q: Can I trust "Likely Safe" websites?**
A: Yes, they're in our trusted database. But always use standard security practices (strong passwords, 2FA, HTTPS).

**Q: What should I do if a trusted domain gets flagged as suspicious?**
A: Rare, but verify the URL carefully. Check for typos. Official sites use exact domain names only.

**Q: How often is the trusted database updated?**
A: Regularly. If your legitimate domain is flagged as unknown, contact us to add it.

**Q: Can I bypass a fraud warning?**
A: Not recommended. If you believe it's safe, verify independently before proceeding.

**Q: How accurate is this system?**
A: 91.7% test accuracy. Some edge cases exist, but system defaults to caution.

---

## Report Suspicious Websites

### How to Report:
1. Click "Report this Fraud" button on detection page
2. Email: cybercrime@example.com
3. Website: www.cybercrime.gov.in
4. Phone: +91-XXXX-XXXX

### What to Include:
- Suspicious domain/URL
- What it claimed to be
- Screenshot if possible
- Date and time

---

## Glossary

| Term | Definition |
|------|-----------|
| **Phishing** | Fake websites pretending to be real companies |
| **Fraud Score** | Number 0-100 indicating risk level |
| **TLD** | Top-Level Domain (.com, .site, .xyz, etc.) |
| **Brand Impersonation** | Fake domain using real brand name |
| **2FA** | Two-Factor Authentication (extra security) |
| **HTTPS** | Secure connection (lock 🔒 icon) |
| **Trusted Domain** | Official website verified in database |

---

## Need Help?

- 📧 Email: support@cybercrime.gov.in
- 📱 Phone: +91-XXXX-XXXX-XXXX
- 🌐 Website: www.cybersecurity.gov.in
- 📱 Download official apps only from:
  - Apple App Store
  - Google Play Store

---

**Remember: When in doubt, DO NOT enter sensitive information. Verify independently first.**

**Stay Safe Online! 🛡️**
