import re
import requests
import tldextract
import validators
from urllib.parse import urlparse
from datetime import datetime, timedelta
import socket
import ssl
try:
    import whois
except ImportError:
    whois = None
from bs4 import BeautifulSoup

class URLAnalyzer:
    """Comprehensive URL analysis for phishing detection"""
    
    def __init__(self):
        self.suspicious_keywords = [
            'secure', 'account', 'update', 'verify', 'login', 'signin',
            'banking', 'paypal', 'ebay', 'amazon', 'confirm', 'suspend',
            'restore', 'click', 'urgent', 'important', 'security', 'alert'
        ]
        
        self.suspicious_tlds = ['.tk', '.ml', '.ga', '.cf', '.gq', '.xyz', '.top', '.zip']
        
    def analyze_url(self, url):
        """Main analysis function"""
        features = {}
        
        try:
            # Ensure URL has scheme
            if not url.startswith(('http://', 'https://')):
                url = 'http://' + url
            
            # Validate URL format
            if not validators.url(url):
                return {'valid': False, 'error': 'Invalid URL format'}
            
            parsed = urlparse(url)
            domain_info = tldextract.extract(url)
            
            features['url'] = url
            features['valid'] = True
            
            # 1. HTTPS Check
            features['has_https'] = parsed.scheme == 'https'
            features['https_score'] = 10 if features['has_https'] else -10
            
            # 2. Domain Age Check
            age_result = self.check_domain_age(domain_info.registered_domain)
            features['domain_age'] = age_result['age']
            features['domain_age_score'] = age_result['score']
            features['domain_registered'] = age_result['registered']
            
            # 3. URL Length Check
            features['url_length'] = len(url)
            features['url_length_score'] = -5 if len(url) > 75 else 5
            
            # 4. Special Characters Check
            features['special_char_count'] = self.count_special_chars(url)
            features['special_char_score'] = -3 if features['special_char_count'] > 5 else 3
            
            # 5. IP Address in URL
            features['has_ip'] = self.has_ip_address(parsed.netloc)
            features['ip_score'] = -15 if features['has_ip'] else 5
            
            # 6. Subdomain Check
            features['subdomain_count'] = len(domain_info.subdomain.split('.')) if domain_info.subdomain else 0
            features['subdomain_score'] = -5 if features['subdomain_count'] > 2 else 3
            
            # 7. Suspicious Keywords
            features['suspicious_keywords_found'] = self.find_suspicious_keywords(url)
            features['keyword_score'] = -5 * len(features['suspicious_keywords_found'])
            
            # 8. TLD Check
            features['tld'] = domain_info.suffix
            features['suspicious_tld'] = any(tld in url.lower() for tld in self.suspicious_tlds)
            features['tld_score'] = -10 if features['suspicious_tld'] else 5
            
            # 9. URL Shortener Check
            features['is_shortened'] = self.is_url_shortener(domain_info.domain)
            features['shortener_score'] = -8 if features['is_shortened'] else 0
            
            # 10. @ Symbol Check
            features['has_at_symbol'] = '@' in url
            features['at_symbol_score'] = -10 if features['has_at_symbol'] else 0
            
            # 11. Double Slash in Path
            features['double_slash_in_path'] = '//' in parsed.path
            features['double_slash_score'] = -5 if features['double_slash_in_path'] else 0
            
            # 12. Prefix/Suffix Check
            features['has_prefix_suffix'] = '-' in domain_info.domain
            features['prefix_suffix_score'] = -3 if features['has_prefix_suffix'] else 0
            
            # Calculate total score
            score_keys = [k for k in features.keys() if k.endswith('_score')]
            features['total_score'] = sum(features[k] for k in score_keys)
            
            # Determine result
            if features['total_score'] >= 15:
                features['result'] = 'safe'
                features['risk_level'] = 'Low Risk'
                features['color'] = 'success'
            elif features['total_score'] >= -10:
                features['result'] = 'suspicious'
                features['risk_level'] = 'Medium Risk'
                features['color'] = 'warning'
            else:
                features['result'] = 'phishing'
                features['risk_level'] = 'High Risk - Likely Phishing'
                features['color'] = 'danger'
            
            # Confidence percentage
            features['confidence'] = min(100, max(0, (features['total_score'] + 50)))
            
            return features
            
        except Exception as e:
            return {
                'valid': False,
                'error': f'Analysis error: {str(e)}',
                'result': 'error'
            }
    
    def check_domain_age(self, domain):
        """Check domain registration age"""
        try:
            if whois is None:
                # Whois library not available
                return {'age': None, 'score': 0, 'registered': False}
            
            domain_info = whois.whois(domain)
            
            if domain_info.creation_date:
                if isinstance(domain_info.creation_date, list):
                    creation_date = domain_info.creation_date[0]
                else:
                    creation_date = domain_info.creation_date
                
                age = (datetime.now() - creation_date).days
                
                if age < 30:
                    return {'age': age, 'score': -15, 'registered': True}
                elif age < 180:
                    return {'age': age, 'score': -5, 'registered': True}
                elif age < 365:
                    return {'age': age, 'score': 5, 'registered': True}
                else:
                    return {'age': age, 'score': 10, 'registered': True}
            
            return {'age': None, 'score': -10, 'registered': False}
            
        except Exception:
            return {'age': None, 'score': -5, 'registered': False}
    
    def count_special_chars(self, url):
        """Count special characters in URL"""
        special_chars = ['@', '?', '-', '=', '.', '#', '%', '+', '$', '!', '*', ',', '//']
        return sum(url.count(char) for char in special_chars)
    
    def has_ip_address(self, netloc):
        """Check if URL contains IP address"""
        ip_pattern = re.compile(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}')
        return bool(ip_pattern.search(netloc))
    
    def find_suspicious_keywords(self, url):
        """Find suspicious keywords in URL"""
        url_lower = url.lower()
        found = [kw for kw in self.suspicious_keywords if kw in url_lower]
        return found
    
    def is_url_shortener(self, domain):
        """Check if domain is a URL shortener"""
        shorteners = ['bit.ly', 'goo.gl', 'tinyurl', 'ow.ly', 't.co', 'tiny.cc', 'is.gd']
        return any(short in domain.lower() for short in shorteners)


class EmailAnalyzer:
    """Email phishing analysis"""
    
    def __init__(self):
        self.suspicious_keywords = [
            'urgent', 'immediate action', 'verify your account', 'suspended',
            'confirm your identity', 'click here', 'act now', 'limited time',
            'congratulations', 'you have won', 'claim your prize', 'reset password',
            'update required', 'unusual activity', 'security alert', 'expire'
        ]
        
        self.legitimate_domains = [
            'gmail.com', 'yahoo.com', 'outlook.com', 'hotmail.com',
            'paypal.com', 'amazon.com', 'apple.com', 'microsoft.com'
        ]
    
    def analyze_email(self, sender_name, sender_email, subject, body):
        """Analyze email for phishing indicators"""
        features = {}
        
        try:
            # 1. Sender Domain Check
            sender_domain = sender_email.split('@')[-1] if '@' in sender_email else ''
            features['sender_domain'] = sender_domain
            features['domain_mismatch'] = self.check_domain_mismatch(sender_name, sender_domain)
            features['domain_score'] = -15 if features['domain_mismatch'] else 5
            
            # 2. Suspicious Keywords in Subject
            subject_keywords = self.find_keywords(subject)
            features['subject_keywords'] = subject_keywords
            features['subject_score'] = -5 * len(subject_keywords)
            
            # 3. Suspicious Keywords in Body
            body_keywords = self.find_keywords(body)
            features['body_keywords'] = body_keywords
            features['body_score'] = -3 * len(body_keywords)
            
            # 4. Excessive Urgency
            urgency_words = ['urgent', 'immediately', 'asap', 'now', 'today', 'expire']
            urgency_count = sum(1 for word in urgency_words if word in body.lower() or word in subject.lower())
            features['urgency_count'] = urgency_count
            features['urgency_score'] = -5 if urgency_count >= 2 else 0
            
            # 5. Generic Greetings
            generic_greetings = ['dear customer', 'dear user', 'dear member', 'valued customer']
            has_generic = any(greeting in body.lower() for greeting in generic_greetings)
            features['has_generic_greeting'] = has_generic
            features['greeting_score'] = -5 if has_generic else 0
            
            # 6. Suspicious Links Count
            links = re.findall(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', body)
            features['link_count'] = len(links)
            features['links'] = links[:3]  # Store first 3 links
            features['link_score'] = -5 if len(links) > 3 else 0
            
            # 7. Misspellings in Sender Name
            features['name_issues'] = self.check_sender_name_issues(sender_name)
            features['name_score'] = -5 if features['name_issues'] else 0
            
            # 8. Attachment Mentions
            attachment_words = ['attachment', 'attached', 'document', 'invoice', 'pdf', 'zip']
            has_attachment_mention = any(word in body.lower() for word in attachment_words)
            features['has_attachment_mention'] = has_attachment_mention
            features['attachment_score'] = -3 if has_attachment_mention else 0
            
            # Calculate total score
            score_keys = [k for k in features.keys() if k.endswith('_score')]
            features['total_score'] = sum(features[k] for k in score_keys)
            
            # Determine result
            if features['total_score'] >= 0:
                features['result'] = 'safe'
                features['risk_level'] = 'Low Risk'
                features['color'] = 'success'
            elif features['total_score'] >= -15:
                features['result'] = 'suspicious'
                features['risk_level'] = 'Medium Risk'
                features['color'] = 'warning'
            else:
                features['result'] = 'phishing'
                features['risk_level'] = 'High Risk - Likely Phishing'
                features['color'] = 'danger'
            
            features['confidence'] = min(100, max(0, (features['total_score'] + 50) * 2))
            
            return features
            
        except Exception as e:
            return {'error': str(e), 'result': 'error'}
    
    def check_domain_mismatch(self, sender_name, sender_domain):
        """Check if sender name and domain match"""
        name_lower = sender_name.lower()
        
        # Check for common company names
        companies = ['paypal', 'amazon', 'google', 'microsoft', 'apple', 'bank', 'netflix']
        
        for company in companies:
            if company in name_lower and company not in sender_domain:
                return True
        
        return False
    
    def find_keywords(self, text):
        """Find suspicious keywords in text"""
        text_lower = text.lower()
        found = [kw for kw in self.suspicious_keywords if kw in text_lower]
        return found
    
    def check_sender_name_issues(self, sender_name):
        """Check for issues in sender name"""
        # Check for excessive numbers or special characters
        if re.search(r'\d{3,}', sender_name):
            return True
        if len(re.findall(r'[^a-zA-Z0-9\s]', sender_name)) > 3:
            return True
        return False
