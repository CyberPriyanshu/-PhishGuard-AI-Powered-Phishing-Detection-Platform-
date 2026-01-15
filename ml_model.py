import numpy as np
import pandas as pd
import re
import tldextract
from urllib.parse import urlparse
import validators
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import joblib
import os

class PhishingMLModel:
    """Machine Learning model for phishing detection"""
    
    def __init__(self):
        self.model = None
        self.scaler = None
        self.feature_names = []
        self.model_path = 'ml_model/phishing_model.joblib'
        self.scaler_path = 'ml_model/scaler.joblib'
        
        # Ensure ml_model directory exists
        os.makedirs('ml_model', exist_ok=True)
        
        # Try to load existing model, otherwise create new one
        if os.path.exists(self.model_path) and os.path.exists(self.scaler_path):
            self.load_model()
        else:
            self.train_default_model()
    
    def extract_features(self, url):
        """Extract 30+ features from URL for ML prediction"""
        features = {}
        
        try:
            # Ensure URL has scheme
            if not url.startswith(('http://', 'https://')):
                url = 'http://' + url
            
            # Validate URL
            if not validators.url(url):
                return None
            
            parsed = urlparse(url)
            domain_info = tldextract.extract(url)
            
            # Feature 1-5: URL Length Features
            features['url_length'] = len(url)
            features['domain_length'] = len(domain_info.domain)
            features['path_length'] = len(parsed.path)
            features['query_length'] = len(parsed.query) if parsed.query else 0
            features['fragment_length'] = len(parsed.fragment) if parsed.fragment else 0
            
            # Feature 6-10: Special Character Counts
            features['dot_count'] = url.count('.')
            features['hyphen_count'] = url.count('-')
            features['underscore_count'] = url.count('_')
            features['slash_count'] = url.count('/')
            features['at_count'] = url.count('@')
            
            # Feature 11-15: More Special Characters
            features['question_count'] = url.count('?')
            features['ampersand_count'] = url.count('&')
            features['equals_count'] = url.count('=')
            features['percent_count'] = url.count('%')
            features['hash_count'] = url.count('#')
            
            # Feature 16-20: URL Structure
            features['has_https'] = 1 if parsed.scheme == 'https' else 0
            features['has_ip'] = 1 if self._has_ip_address(parsed.netloc) else 0
            features['subdomain_count'] = len(domain_info.subdomain.split('.')) if domain_info.subdomain else 0
            features['path_depth'] = len([p for p in parsed.path.split('/') if p])
            features['query_param_count'] = len(parsed.query.split('&')) if parsed.query else 0
            
            # Feature 21-25: Suspicious Patterns
            features['double_slash_in_path'] = 1 if '//' in parsed.path else 0
            features['has_port'] = 1 if parsed.port else 0
            features['digit_count'] = sum(c.isdigit() for c in url)
            features['letter_count'] = sum(c.isalpha() for c in url)
            features['digit_to_letter_ratio'] = features['digit_count'] / max(features['letter_count'], 1)
            
            # Feature 26-30: Domain Features
            suspicious_tlds = ['.tk', '.ml', '.ga', '.cf', '.gq', '.xyz', '.top', '.zip']
            features['suspicious_tld'] = 1 if any(tld in url.lower() for tld in suspicious_tlds) else 0
            
            shorteners = ['bit.ly', 'goo.gl', 'tinyurl', 'ow.ly', 't.co']
            features['is_shortener'] = 1 if any(short in domain_info.domain for short in shorteners) else 0
            
            suspicious_keywords = ['secure', 'account', 'update', 'login', 'verify', 'banking']
            features['suspicious_keyword_count'] = sum(1 for kw in suspicious_keywords if kw in url.lower())
            
            features['has_prefix_suffix'] = 1 if '-' in domain_info.domain else 0
            features['domain_token_count'] = len(re.findall(r'[A-Z][a-z]+', domain_info.domain))
            
            return features
            
        except Exception as e:
            print(f"Feature extraction error: {e}")
            return None
    
    def _has_ip_address(self, netloc):
        """Check if URL contains IP address"""
        ip_pattern = re.compile(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}')
        return bool(ip_pattern.search(netloc))
    
    def predict(self, url):
        """Predict if URL is phishing"""
        try:
            features = self.extract_features(url)
            
            if features is None:
                return {
                    'result': 'error',
                    'probability': 0,
                    'confidence': 0,
                    'error': 'Invalid URL or feature extraction failed'
                }
            
            # Convert to DataFrame
            feature_df = pd.DataFrame([features])
            
            # Ensure all required features are present
            for fname in self.feature_names:
                if fname not in feature_df.columns:
                    feature_df[fname] = 0
            
            # Reorder columns to match training
            feature_df = feature_df[self.feature_names]
            
            # Scale features
            if self.scaler:
                feature_array = self.scaler.transform(feature_df)
            else:
                feature_array = feature_df.values
            
            # Predict
            prediction = self.model.predict(feature_array)[0]
            probability = self.model.predict_proba(feature_array)[0]
            
            phishing_prob = probability[1]  # Probability of being phishing
            
            # Determine result
            if phishing_prob >= 0.7:
                result = 'phishing'
                risk_level = 'High Risk'
                color = 'danger'
            elif phishing_prob >= 0.4:
                result = 'suspicious'
                risk_level = 'Medium Risk'
                color = 'warning'
            else:
                result = 'safe'
                risk_level = 'Low Risk'
                color = 'success'
            
            return {
                'result': result,
                'risk_level': risk_level,
                'color': color,
                'probability': round(phishing_prob * 100, 2),
                'confidence': round(max(phishing_prob, 1 - phishing_prob) * 100, 2),
                'features': features
            }
            
        except Exception as e:
            return {
                'result': 'error',
                'probability': 0,
                'confidence': 0,
                'error': str(e)
            }
    
    def train_default_model(self):
        """Train a default model with synthetic data"""
        print("Training default phishing detection model...")
        
        # Create synthetic training data
        np.random.seed(42)
        
        # Generate features for legitimate URLs
        n_legit = 500
        legit_features = {
            'url_length': np.random.normal(40, 15, n_legit),
            'domain_length': np.random.normal(10, 3, n_legit),
            'path_length': np.random.normal(15, 10, n_legit),
            'query_length': np.random.normal(5, 10, n_legit),
            'fragment_length': np.random.normal(2, 5, n_legit),
            'dot_count': np.random.normal(2, 1, n_legit),
            'hyphen_count': np.random.normal(0, 1, n_legit),
            'underscore_count': np.random.normal(0, 1, n_legit),
            'slash_count': np.random.normal(3, 2, n_legit),
            'at_count': np.zeros(n_legit),
            'question_count': np.random.binomial(1, 0.3, n_legit),
            'ampersand_count': np.random.normal(0, 2, n_legit),
            'equals_count': np.random.normal(0, 2, n_legit),
            'percent_count': np.random.normal(0, 1, n_legit),
            'hash_count': np.random.binomial(1, 0.2, n_legit),
            'has_https': np.random.binomial(1, 0.8, n_legit),
            'has_ip': np.zeros(n_legit),
            'subdomain_count': np.random.poisson(1, n_legit),
            'path_depth': np.random.poisson(2, n_legit),
            'query_param_count': np.random.poisson(1, n_legit),
            'double_slash_in_path': np.zeros(n_legit),
            'has_port': np.random.binomial(1, 0.1, n_legit),
            'digit_count': np.random.normal(5, 3, n_legit),
            'letter_count': np.random.normal(30, 10, n_legit),
            'digit_to_letter_ratio': np.random.normal(0.2, 0.1, n_legit),
            'suspicious_tld': np.random.binomial(1, 0.05, n_legit),
            'is_shortener': np.random.binomial(1, 0.1, n_legit),
            'suspicious_keyword_count': np.random.binomial(1, 0.2, n_legit),
            'has_prefix_suffix': np.random.binomial(1, 0.3, n_legit),
            'domain_token_count': np.random.poisson(2, n_legit),
        }
        
        # Generate features for phishing URLs
        n_phish = 500
        phish_features = {
            'url_length': np.random.normal(80, 25, n_phish),
            'domain_length': np.random.normal(15, 5, n_phish),
            'path_length': np.random.normal(30, 15, n_phish),
            'query_length': np.random.normal(20, 15, n_phish),
            'fragment_length': np.random.normal(5, 8, n_phish),
            'dot_count': np.random.normal(5, 2, n_phish),
            'hyphen_count': np.random.normal(3, 2, n_phish),
            'underscore_count': np.random.normal(2, 2, n_phish),
            'slash_count': np.random.normal(5, 3, n_phish),
            'at_count': np.random.binomial(1, 0.3, n_phish),
            'question_count': np.random.binomial(1, 0.6, n_phish),
            'ampersand_count': np.random.normal(3, 3, n_phish),
            'equals_count': np.random.normal(3, 3, n_phish),
            'percent_count': np.random.normal(2, 2, n_phish),
            'hash_count': np.random.binomial(1, 0.4, n_phish),
            'has_https': np.random.binomial(1, 0.3, n_phish),
            'has_ip': np.random.binomial(1, 0.4, n_phish),
            'subdomain_count': np.random.poisson(3, n_phish),
            'path_depth': np.random.poisson(4, n_phish),
            'query_param_count': np.random.poisson(3, n_phish),
            'double_slash_in_path': np.random.binomial(1, 0.3, n_phish),
            'has_port': np.random.binomial(1, 0.2, n_phish),
            'digit_count': np.random.normal(15, 8, n_phish),
            'letter_count': np.random.normal(50, 20, n_phish),
            'digit_to_letter_ratio': np.random.normal(0.4, 0.2, n_phish),
            'suspicious_tld': np.random.binomial(1, 0.5, n_phish),
            'is_shortener': np.random.binomial(1, 0.3, n_phish),
            'suspicious_keyword_count': np.random.poisson(3, n_phish),
            'has_prefix_suffix': np.random.binomial(1, 0.7, n_phish),
            'domain_token_count': np.random.poisson(4, n_phish),
        }
        
        # Combine data
        legit_df = pd.DataFrame(legit_features)
        legit_df['label'] = 0
        
        phish_df = pd.DataFrame(phish_features)
        phish_df['label'] = 1
        
        data = pd.concat([legit_df, phish_df], ignore_index=True)
        
        # Shuffle data
        data = data.sample(frac=1, random_state=42).reset_index(drop=True)
        
        # Split features and labels
        X = data.drop('label', axis=1)
        y = data['label']
        
        self.feature_names = list(X.columns)
        
        # Scale features
        self.scaler = StandardScaler()
        X_scaled = self.scaler.fit_transform(X)
        
        # Train Random Forest model
        self.model = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            random_state=42,
            n_jobs=-1
        )
        self.model.fit(X_scaled, y)
        
        # Save model
        os.makedirs('ml_model', exist_ok=True)
        self.save_model()
        
        print("Model trained successfully!")
        print(f"Training accuracy: {self.model.score(X_scaled, y):.2%}")
    
    def save_model(self):
        """Save model and scaler"""
        joblib.dump(self.model, self.model_path)
        joblib.dump(self.scaler, self.scaler_path)
        print("Model saved successfully!")
    
    def load_model(self):
        """Load existing model and scaler"""
        try:
            self.model = joblib.load(self.model_path)
            self.scaler = joblib.load(self.scaler_path)
            self.feature_names = self.scaler.feature_names_in_.tolist()
            print("Model loaded successfully!")
        except Exception as e:
            print(f"Error loading model: {e}")
            self.train_default_model()
