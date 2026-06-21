"""
🔒 FRAUDULENT WEBSITE DETECTION ENGINE
Enhanced fraud detection system for detecting phishing, fake banking portals, 
fake shopping websites, scam domains, and brand impersonation websites.
"""

import re
from urllib.parse import urlparse
from datetime import datetime, timedelta

class FraudDetectionEngine:
    """
    Advanced fraud detection engine with multiple detection rules
    """
    
    # TRUSTED DOMAINS DATABASE - Only officially verified domains
    TRUSTED_DOMAINS = {
        'amazon': ['amazon.com', 'amazon.in', 'amazon.co.uk', 'amazon.de', 'amazon.fr'],
        'flipkart': ['flipkart.com'],
        'meesho': ['meesho.com'],
        'paytm': ['paytm.com'],
        'sbi': ['sbi.co.in', 'onlinesbi.com'],
        'hdfc': ['hdfcbank.com'],
        'icici': ['icicibank.com'],
        'axis': ['axisbank.com'],
        'bob': ['bankofbaroda.com'],
        'pnb': ['pnbindia.com'],
        'canara': ['canarabank.com'],
        'union': ['unionbankofindia.com'],
        'upi': ['upi.gov.in'],
        'google': ['google.com', 'google.co.in'],
        'microsoft': ['microsoft.com'],
        'apple': ['apple.com'],
        'facebook': ['facebook.com'],
        'whatsapp': ['whatsapp.com'],
        'instagram': ['instagram.com'],
        'twitter': ['twitter.com', 'x.com'],
        'linkedin': ['linkedin.com'],
        'youtube': ['youtube.com'],
        'github': ['github.com'],
        'stackoverflow': ['stackoverflow.com'],
        'wikipedia': ['wikipedia.org'],
        'wikipedia-en': ['en.wikipedia.org']
    }
    
    # High-risk TLDs commonly used for phishing
    HIGH_RISK_TLDS = [
        '.site', '.xyz', '.top', '.click', '.work', '.live', '.online',
        '.shop', '.win', '.loan', '.review', '.stream', '.tk', '.ml',
        '.ga', '.cf', '.pw', '.link', '.date', '.trade', '.faith'
    ]
    
    # Suspicious keywords indicating scams
    SUSPICIOUS_KEYWORDS = [
        'login', 'verify', 'update', 'reward', 'offer', 'gift', 'bonus',
        'prize', 'winner', 'free', 'kyc', 'secure', 'payment', 'claim',
        'otp', 'confirm', 'activate', 'urgent', 'action', 'account',
        'limited', 'time', 'expire', 'expire', 'click', 'here', 'now',
        'urgent', 'confirm', 'authenticate', 'validate', 'authorize'
    ]
    
    def __init__(self):
        self.fraud_score = 0
        self.detected_risks = []
        self.confidence = 0
    
    def analyze_url(self, url):
        """
        Main method to analyze URL for fraud
        Returns: {
            'status': 'Likely Safe' | 'Unknown Website' | 'Fraudulent Website',
            'fraud_score': 0-100,
            'risk_level': 'Low' | 'Medium' | 'High' | 'Critical',
            'confidence': 0-100,
            'detected_risks': [],
            'recommendations': []
        }
        """
        self.fraud_score = 0
        self.detected_risks = []
        self.is_unknown = False  # Track if domain is unknown/untrusted
        
        # Normalize URL
        url = url.lower().strip()
        if not url.startswith(('http://', 'https://')):
            url = 'http://' + url
        
        try:
            parsed = urlparse(url)
            domain = parsed.netloc.replace('www.', '')
        except:
            return self._get_fraud_result()
        
        # Apply all detection rules
        self._rule0_check_trusted_domains(domain)  # NEW: Check if in trusted database
        self._rule1_brand_impersonation(domain)     # IMPROVED: Brand impersonation
        self._rule2_random_looking_domains(domain)  # NEW: Random character detection
        self._rule3_suspicious_tld(domain)          # Enhanced TLDs
        self._rule4_keyword_based_scam(domain)
        self._rule5_excessive_hyphen(domain)
        self._rule6_domain_length(domain)
        self._rule7_random_characters(domain)
        self._rule8_domain_age(domain)              # NEW: Domain age check
        
        # Calculate final fraud score and confidence
        self._calculate_final_score()
        
        return self._get_fraud_result(domain)
    
    def _rule0_check_trusted_domains(self, domain):
        """
        Rule 0: Check if domain is in trusted database
        If NOT found in trusted domains, mark as unknown
        """
        is_trusted = False
        
        # Check against trusted domains
        for brand, official_domains in self.TRUSTED_DOMAINS.items():
            if domain in official_domains:
                is_trusted = True
                print(f"✅ [Rule 0] Domain is TRUSTED: {domain}")
                break
        
        if not is_trusted:
            self.is_unknown = True
            self.detected_risks.append('⚠️ Unknown Domain: Not in trusted database')
            print(f"⚠️ [Rule 0] Domain is UNKNOWN (not trusted): {domain}")
    
    def _rule1_brand_impersonation(self, domain):
        """
        Rule 1: Brand Impersonation Detection (IMPROVED)
        Detects if domain contains brand name but is not official
        Fraud Score += 50 (increased from 35)
        """
        for brand, official_domains in self.TRUSTED_DOMAINS.items():
            if brand in domain and len(domain) > len(brand):
                # Check if it's the official domain
                if domain not in official_domains:
                    self.fraud_score += 50  # INCREASED from 35
                    self.detected_risks.append('🚨 Brand Impersonation Detected (HIGH RISK)')
                    print(f"🚨 [Rule 1] Brand impersonation detected: {brand} in {domain}")
                    break
    
    def _rule2_random_looking_domains(self, domain):
        """
        Rule 2: Random-Looking Domains Detection (NEW)
        Detects domains with random character sequences
        Example: ancjkfmlsd.com, xkqwejzn.net (NOT paytm or legitimate words)
        Fraud Score += 30
        """
        # List of legitimate short words to exclude
        legitimate_words = [
            'paytm', 'flipkart', 'amazon', 'google', 'uber', 'skype', 'slack',
            'github', 'reddit', 'quora', 'bing', 'qwest', 'tsc', 'ftp', 'smtp',
            'chrome', 'firefox', 'firefox', 'swift', 'lynx'
        ]
        
        # Remove hyphens, numbers and TLD for analysis
        domain_parts = domain.split('.')
        domain_name = domain_parts[0]  # Get just the domain name without TLD
        
        # Skip if it's a known legitimate short word
        if domain_name.lower() in legitimate_words:
            return
        
        # For very short domains (< 5 chars), don't flag as random
        if len(domain_name) < 6:
            return
        
        # Check for random-looking sequences
        # 1. Multiple consonants in a row (7+ consecutive consonants)
        consonants_pattern = re.findall(r'[bcdfghjklmnpqrstvwxyz]{7,}', domain_name)
        
        # 2. Very high consonant ratio (>85%) with very few vowels
        vowels = len(re.findall(r'[aeiou]', domain_name))
        consonants = len(re.findall(r'[bcdfghjklmnpqrstvwxyz]', domain_name))
        
        is_random = False
        
        if consonants_pattern:
            is_random = True
            print(f"🔀 [Rule 2] Random consonant pattern found: {consonants_pattern}")
        
        # Only flag if extremely high consonant ratio (>85%) AND very few vowels
        if domain_name and consonants > 0 and len(domain_name) > 6:
            consonant_ratio = consonants / len(domain_name)
            if consonant_ratio > 0.85 and vowels <= 1:
                is_random = True
                print(f"🔀 [Rule 2] High consonant ratio ({consonant_ratio:.1%}): {domain_name}")
        
        if is_random:
            self.fraud_score += 30
            self.detected_risks.append('🔀 Random Characters: Domain looks randomly generated')
            print(f"🔀 [Rule 2] Random-looking domain detected: {domain}")
    
    def _rule3_suspicious_tld(self, domain):
        """
        Rule 3: Suspicious Top-Level Domains (IMPROVED)
        Checks if domain uses high-risk TLDs
        Fraud Score += 20 (increased from 25)
        """
        suspicious_tlds = [
            '.site', '.xyz', '.top', '.click', '.work', '.live', '.online',
            '.shop', '.win', '.loan', '.review', '.stream', '.tk', '.ml',
            '.ga', '.cf', '.pw', '.link', '.date', '.trade', '.faith'
        ]
        
        for tld in suspicious_tlds:
            if domain.endswith(tld):
                self.fraud_score += 20
                self.detected_risks.append(f'⚠️ Suspicious TLD: {tld}')
                print(f"⚠️ [Rule 3] Suspicious TLD detected: {tld}")
                break
    
    def _rule4_keyword_based_scam(self, domain):
        """
        Rule 4: Keyword-Based Scam Detection
        Detects suspicious keywords associated with phishing
        """
        suspicious_keywords = [
            'login', 'verify', 'update', 'reward', 'offer', 'gift', 'bonus',
            'prize', 'winner', 'free', 'kyc', 'secure', 'payment', 'claim',
            'otp', 'confirm', 'activate', 'urgent', 'action', 'account',
            'limited', 'time', 'expire', 'click', 'here', 'now',
            'authenticate', 'validate', 'authorize'
        ]
        
        keyword_count = 0
        for keyword in suspicious_keywords:
            if keyword in domain:
                keyword_count += 1
        
        if keyword_count > 0:
            self.fraud_score += (keyword_count * 8)
            self.detected_risks.append(f'🔍 Suspicious Keywords: {keyword_count} found')
            print(f"🔍 [Rule 4] Suspicious keywords detected: {keyword_count}")
    
    def _rule5_excessive_hyphen(self, domain):
        """
        Rule 5: Excessive Hyphen Detection
        Detects domains with multiple hyphens (common in phishing)
        """
        hyphen_count = domain.count('-')
        if hyphen_count >= 2:
            self.fraud_score += (hyphen_count * 5)
            self.detected_risks.append(f'❌ Excessive Hyphens: {hyphen_count} found')
            print(f"❌ [Rule 5] Excessive hyphens detected: {hyphen_count}")
    
    def _rule6_domain_length(self, domain):
        """
        Rule 6: Domain Length Analysis
        Longer domains are more likely to be phishing attempts
        """
        if len(domain) > 25:
            self.fraud_score += 10
            self.detected_risks.append(f'📏 Long Domain: {len(domain)} characters')
            print(f"📏 [Rule 6] Domain too long: {len(domain)} characters")
    
    def _rule7_random_characters(self, domain):
        """
        Rule 7: Random Character Detection
        Detects random numbers/characters in domain
        """
        random_pattern = re.compile(r'[a-z]\d[a-z]\d|[0-9]{3,}')
        
        if random_pattern.search(domain):
            self.fraud_score += 15
            self.detected_risks.append('� Random Patterns: Suspicious sequences found')
            print(f"🔀 [Rule 7] Random characters detected in domain")
    
    def _rule8_domain_age(self, domain):
        """
        Rule 8: Domain Age Check (NEW)
        Domains less than 6 months old are flagged
        Note: This is simplified - in production, use WHOIS API
        Fraud Score += 25
        """
        # Simplified check - in production, use real WHOIS API
        # For now, we'll note that new domains are suspicious
        # This would need actual domain registration data
        self.detected_risks.append('⏱️ Note: Domain age verification requires WHOIS API')
        print(f"ℹ️ [Rule 8] Domain age check: Requires WHOIS API integration")
    
    def _calculate_final_score(self):
        """
        Calculate final fraud score and confidence
        """
        # Cap fraud score at 100
        self.fraud_score = min(self.fraud_score, 100)
        
        # Confidence calculation based on number of detected risks
        self.confidence = min(50 + (len(self.detected_risks) * 10), 99)
    
    def _get_fraud_result(self, domain='unknown'):
        """
        Generate final fraud detection result with NEW classification
        
        Classification:
        0-20 = Likely Safe
        21-50 = Unknown / Suspicious
        51-100 = Fraudulent Website
        """
        # NEW LOGIC: Determine status based on fraud score AND unknown flag
        if self.fraud_score <= 20:
            # Very low score
            if self.is_unknown and self.fraud_score == 0:
                # Unknown domain with NO risk signals = Unknown Website
                status = '⚠️ Unknown Website'
                risk_level = 'Medium'
                classification = 'UNKNOWN'
            else:
                # Known domain or low score with some risks = Likely Safe
                status = '✅ Likely Safe'
                risk_level = 'Low'
                classification = 'SAFE'
        elif self.fraud_score <= 50:
            status = '⚠️ Unknown / Suspicious'
            risk_level = 'Medium'
            classification = 'SUSPICIOUS' if self.fraud_score >= 20 else 'UNKNOWN'
        else:
            status = '🚨 Fraudulent Website'
            risk_level = 'High' if self.fraud_score < 80 else 'Critical'
            classification = 'FRAUDULENT'
        
        # Generate recommendations
        recommendations = self._get_recommendations(status, classification)
        
        return {
            'website': domain,
            'status': status,
            'fraud_score': self.fraud_score,
            'risk_level': risk_level,
            'confidence': self.confidence,
            'detected_risks': self.detected_risks,
            'recommendations': recommendations,
            'classification': classification,
            'is_unknown': self.is_unknown
        }
    
    def _get_recommendations(self, status, classification):
        """
        Generate recommendations based on fraud status
        """
        if 'Fraudulent' in status:
            return [
                '❌ Do NOT enter credentials',
                '❌ Do NOT share OTP or 2FA codes',
                '❌ Avoid financial transactions',
                '❌ Report this website to authorities',
                '✅ Use official website from browser history/bookmarks',
                '✅ Contact official customer support directly'
            ]
        elif 'Unknown' in status:
            return [
                '⚠️ Domain not verified in trusted database',
                '⚠️ Exercise caution before entering sensitive data',
                '⚠️ Verify domain authenticity independently',
                '✅ Contact official support to confirm legitimacy',
                '✅ Look for security badges and HTTPS',
                '✅ Check official website for correct domain'
            ]
        elif 'Suspicious' in status:
            return [
                '⚠️ Verify domain carefully before entering data',
                '⚠️ Do not share sensitive information',
                '✅ Use official website if available',
                '✅ Contact support for verification'
            ]
        else:
            return [
                '✅ Website appears safe',
                '✅ Standard security practices still recommended'
            ]


def check_fraud_url_enhanced(url):
    """
    Main function to check if URL is fraudulent
    """
    engine = FraudDetectionEngine()
    result = engine.analyze_url(url)
    return result


# Example usage
if __name__ == "__main__":
    test_urls = [
        # FRAUDULENT - Brand Impersonation + Suspicious TLD
        'meesho-abc.site',
        'amazon-offer.xyz',
        'sbi-verify.site',
        'paytm-secure-login.xyz',
        
        # TRUSTED - Official domains
        'flipkart.com',
        'amazon.com',
        'google.com',
        'paytm.com',
        
        # UNKNOWN - Not in trusted database
        'unknown-website.com',
        'random-domain.net',
        
        # SUSPICIOUS - Random characters
        'ancjkfmlsd.com',
        'xkqwejzn.net',
    ]
    
    print("=" * 100)
    print("🔒 FRAUDULENT WEBSITE DETECTION ENGINE - IMPROVED TEST RESULTS")
    print("=" * 100)
    
    for url in test_urls:
        print(f"\n📍 Analyzing: {url}")
        result = check_fraud_url_enhanced(url)
        print(f"Status: {result['status']}")
        print(f"Fraud Score: {result['fraud_score']}/100")
        print(f"Risk Level: {result['risk_level']}")
        print(f"Classification: {result['classification']}")
        print(f"Is Unknown: {result['is_unknown']}")
        print(f"Confidence: {result['confidence']}%")
        if result['detected_risks']:
            print(f"Detected Risks: {', '.join(result['detected_risks'][:3])}")
        print("-" * 100)
