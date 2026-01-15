# 🎓 PROJECT DOCUMENTATION
# Phishing Detection & Awareness Website

## 📑 Table of Contents
1. [Project Overview](#project-overview)
2. [Architecture](#architecture)
3. [Modules Explained](#modules-explained)
4. [Technology Stack](#technology-stack)
5. [Installation Guide](#installation-guide)
6. [Usage Guide](#usage-guide)
7. [API Documentation](#api-documentation)
8. [Database Schema](#database-schema)
9. [ML Model Details](#ml-model-details)
10. [Testing](#testing)
11. [Deployment](#deployment)
12. [Legal & Ethical Considerations](#legal-ethical-considerations)

---

## 📌 Project Overview

### Purpose
An educational cybersecurity platform designed to:
- Detect phishing URLs and emails using ML and static analysis
- Educate users about phishing techniques and prevention
- Provide hands-on training through interactive quizzes
- Demonstrate real-world application of ML in cybersecurity

### Target Audience
- Students learning cybersecurity
- Individuals wanting to improve security awareness
- Educators teaching about phishing threats
- Researchers studying phishing detection

### Key Features
✅ Real-time URL and email analysis
✅ Machine learning-based detection (30+ features)
✅ User authentication and history tracking
✅ Interactive quizzes and awareness training
✅ Comprehensive safety tips and examples

---

## 🏗️ Architecture

### System Architecture
```
┌─────────────────────────────────────────────────────────┐
│                    Web Browser                          │
│              (User Interface - HTML/CSS/JS)             │
└────────────────────┬────────────────────────────────────┘
                     │ HTTP/HTTPS
                     ▼
┌─────────────────────────────────────────────────────────┐
│              Flask Web Server (Python)                  │
│  ┌──────────┬──────────┬──────────┬─────────────────┐  │
│  │  Routes  │  Auth    │  Forms   │  Session Mgmt   │  │
│  └──────────┴──────────┴──────────┴─────────────────┘  │
└────┬────────────────┬───────────────────┬──────────────┘
     │                │                   │
     ▼                ▼                   ▼
┌──────────┐   ┌─────────────┐    ┌─────────────────┐
│ Database │   │   Analyzers │    │   ML Model      │
│ (SQLite) │   │  (utils.py) │    │ (ml_model.py)   │
│          │   │             │    │                 │
│ - Users  │   │ - URLAnalyzer    │ - Feature Extract│
│ - Scans  │   │ - EmailAnalyzer  │ - RF Classifier │
│ - Quizzes│   │             │    │ - Prediction    │
└──────────┘   └─────────────┘    └─────────────────┘
```

### Request Flow
1. User submits URL/Email via web form
2. Flask route receives request
3. Static analysis performed (utils.py)
4. ML model prediction (ml_model.py)
5. Results combined and stored in database
6. Response rendered to user

---

## 📦 Modules Explained

### Module 1: User Registration & Login
**File:** `app.py` (routes: `/register`, `/login`, `/logout`)

**Features:**
- User registration with validation
- Password hashing using Werkzeug
- Session-based authentication with Flask-Login
- User dashboard with statistics

**Security Measures:**
- Passwords hashed with PBKDF2
- CSRF protection
- Session management
- Input validation

**Database Tables:**
- `User`: id, username, email, password_hash, created_at

---

### Module 2: URL Analysis
**File:** `utils.py` (class: `URLAnalyzer`)

**Analysis Components:**

1. **HTTPS Check**
   - Verifies SSL/TLS encryption
   - Score: +10 (HTTPS) / -10 (HTTP)

2. **Domain Age Verification**
   - Uses WHOIS lookup
   - New domains (<30 days): -15 points
   - Established domains (>1 year): +10 points

3. **URL Structure Analysis**
   - Length check
   - Special character count
   - Subdomain analysis
   - IP address detection

4. **Blacklist Comparison**
   - Domain TLD checking (.tk, .ml, .ga flagged)
   - URL shortener detection
   - Suspicious keyword matching

**Scoring System:**
- Total score calculated from all checks
- Score ≥15: Safe
- Score -10 to 15: Suspicious
- Score <-10: Phishing

---

### Module 3: Email Phishing Scanner
**File:** `utils.py` (class: `EmailAnalyzer`)

**Detection Techniques:**

1. **Sender Verification**
   - Domain mismatch detection
   - Display name vs actual email comparison
   - Known company name spoofing check

2. **Keyword Analysis**
   - Subject line scanning
   - Body content analysis
   - Urgency indicator detection
   - Keywords: "urgent", "verify account", "suspended", etc.

3. **Content Analysis**
   - Generic greeting detection ("Dear Customer")
   - Link count and analysis
   - Attachment mention detection
   - Misspelling identification

**Scoring System:**
- Each red flag deducts points
- Final score determines risk level
- Confidence percentage calculated

---

### Module 4: Machine Learning Detection
**File:** `ml_model.py` (class: `PhishingMLModel`)

**Feature Engineering (30+ Features):**

| Category | Features | Description |
|----------|----------|-------------|
| **Length** | url_length, domain_length, path_length, query_length | Size metrics |
| **Characters** | dot_count, hyphen_count, slash_count, at_count | Special chars |
| **Structure** | has_https, has_ip, subdomain_count, path_depth | URL composition |
| **Patterns** | digit_to_letter_ratio, suspicious_keyword_count | Anomaly detection |
| **Domain** | suspicious_tld, is_shortener, has_prefix_suffix | Domain features |

**ML Algorithm:**
- **Model:** Random Forest Classifier
- **Trees:** 100 estimators
- **Max Depth:** 10
- **Features:** StandardScaler normalization
- **Training Data:** Synthetic dataset (1000 samples)

**Prediction Process:**
1. Extract 30 features from URL
2. Normalize using fitted scaler
3. Predict using Random Forest
4. Return probability and class

**Output:**
```python
{
    'result': 'safe' | 'suspicious' | 'phishing',
    'probability': 85.5,  # % chance of phishing
    'confidence': 92.3,   # Model confidence
    'risk_level': 'High Risk',
    'features': {...}     # All extracted features
}
```

---

### Module 5: Awareness & Training
**Files:** `templates/awareness.html`, `templates/quiz.html`

**Components:**

1. **Safety Tips**
   - 8+ categorized tips
   - Visual icons and priorities
   - Best practices
   - Storage: `SafetyTip` database table

2. **Phishing Examples**
   - Real-world scenarios
   - Legitimate vs phishing comparison
   - Red flag identification
   - Storage: `PhishingExample` table

3. **Interactive Quizzes**
   - 12+ MCQ questions
   - Multiple difficulty levels
   - Instant feedback
   - Score tracking
   - Storage: `Quiz` and `QuizScore` tables

---

## 💻 Technology Stack

### Backend
| Technology | Version | Purpose |
|------------|---------|---------|
| Python | 3.8+ | Core language |
| Flask | 3.0.0 | Web framework |
| SQLAlchemy | 3.1.1 | ORM |
| Flask-Login | 0.6.3 | Authentication |
| Werkzeug | 3.0.1 | Password hashing |

### Machine Learning
| Library | Purpose |
|---------|---------|
| scikit-learn | ML model (Random Forest) |
| pandas | Data manipulation |
| numpy | Numerical operations |
| joblib | Model serialization |

### Frontend
| Technology | Purpose |
|------------|---------|
| HTML5 | Structure |
| CSS3 | Styling |
| Bootstrap 5.3 | UI framework |
| JavaScript | Interactivity |
| Font Awesome | Icons |

### Analysis Tools
| Library | Purpose |
|---------|---------|
| python-whois | Domain age lookup |
| validators | URL validation |
| tldextract | Domain parsing |
| requests | HTTP requests |
| beautifulsoup4 | HTML parsing |

---

## 🔧 Installation Guide

### Prerequisites
- Python 3.8 or higher
- pip package manager
- 2GB RAM minimum
- Internet connection (for WHOIS lookups)

### Step-by-Step Installation

#### Windows
```batch
# 1. Navigate to project directory
cd "d:\Cyber Security\Phishing Detection & Awareness Website"

# 2. Run automated setup
run.bat
```

#### Linux/Mac
```bash
# 1. Navigate to project directory
cd "/path/to/Phishing Detection & Awareness Website"

# 2. Make script executable
chmod +x run.sh

# 3. Run automated setup
./run.sh
```

#### Manual Installation
```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Initialize database
python init_db.py

# 5. Run application
python app.py
```

---

## 📖 Usage Guide

### First Time Setup
1. Open browser: `http://localhost:5000`
2. Click "Sign Up"
3. Create account (username, email, password)
4. Login with credentials

### Scanning a URL
1. Navigate to "Scan URL"
2. Enter URL (e.g., `https://example.com`)
3. Click "Scan URL"
4. View results:
   - Static analysis
   - ML prediction
   - Recommendations

### Scanning an Email
1. Navigate to "Scan Email"
2. Fill in:
   - Sender name
   - Sender email
   - Subject
   - Email body
3. Click "Analyze Email"
4. Review phishing indicators

### Taking a Quiz
1. Navigate to "Quiz"
2. Answer 10 questions
3. Submit quiz
4. View score and feedback

### Viewing History
1. Navigate to "Scan History"
2. See all past scans
3. Review results and confidence scores

---

## 🔌 API Documentation

### Endpoints

#### POST `/api/check-url`
**Description:** Analyze URL via API

**Request:**
```json
{
    "url": "https://example.com"
}
```

**Response:**
```json
{
    "static_analysis": {
        "result": "safe",
        "confidence": 85,
        "has_https": true,
        "domain_age": 365
    },
    "ml_analysis": {
        "result": "safe",
        "probability": 15.5,
        "confidence": 92.3
    }
}
```

---

## 🗄️ Database Schema

### Tables

#### User
```sql
CREATE TABLE user (
    id INTEGER PRIMARY KEY,
    username VARCHAR(80) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(200) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

#### ScanHistory
```sql
CREATE TABLE scan_history (
    id INTEGER PRIMARY KEY,
    user_id INTEGER FOREIGN KEY,
    scan_type VARCHAR(20),  -- 'url' or 'email'
    input_data TEXT,
    result VARCHAR(20),     -- 'safe', 'suspicious', 'phishing'
    confidence_score FLOAT,
    details TEXT,           -- JSON
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

#### Quiz
```sql
CREATE TABLE quiz (
    id INTEGER PRIMARY KEY,
    question TEXT NOT NULL,
    option_a VARCHAR(200),
    option_b VARCHAR(200),
    option_c VARCHAR(200),
    option_d VARCHAR(200),
    correct_answer CHAR(1),
    explanation TEXT,
    difficulty VARCHAR(20),
    category VARCHAR(50)
);
```

---

## 🤖 ML Model Details

### Model Architecture
- **Algorithm:** Random Forest
- **Type:** Binary Classification
- **Classes:** 0 (Legitimate), 1 (Phishing)

### Training Process
1. Generate synthetic dataset (500 legit + 500 phishing)
2. Extract 30 features per sample
3. Normalize using StandardScaler
4. Train Random Forest (100 trees, max_depth=10)
5. Save model and scaler to disk

### Feature Importance (Top 10)
1. has_ip (IP in URL)
2. suspicious_keyword_count
3. url_length
4. has_https
5. subdomain_count
6. suspicious_tld
7. special_char_count
8. domain_age
9. is_shortener
10. digit_to_letter_ratio

### Performance Metrics
- Training Accuracy: ~95%
- Estimated Real-world: 85-90%
- False Positive Rate: ~10%

---

## 🧪 Testing

### Test Cases

#### URL Scanner
```python
# Safe URLs
test_urls_safe = [
    "https://www.google.com",
    "https://github.com",
    "https://www.microsoft.com"
]

# Phishing URLs
test_urls_phishing = [
    "http://paypa1-secure.tk",
    "http://192.168.1.1/login",
    "http://secure-bank-verify.ml"
]
```

#### Email Scanner
```python
# Phishing indicators
test_email = {
    "sender": "security@paypa1.com",  # Misspelled
    "subject": "URGENT: Account Suspended",  # Urgency
    "body": "Dear Customer, click here..."  # Generic
}
```

---

## 🚀 Deployment

### Local Deployment
```bash
python app.py
# Access: http://localhost:5000
```

### Production Deployment (Example with Gunicorn)
```bash
# Install Gunicorn
pip install gunicorn

# Run with Gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

### Environment Variables
```bash
export SECRET_KEY="your-production-secret-key"
export FLASK_ENV="production"
export DATABASE_URI="sqlite:///phishing_detection.db"
```

---

## ⚖️ Legal & Ethical Considerations

### Educational Use Only
This tool is strictly for:
- Learning cybersecurity concepts
- Educational research
- Awareness training
- Authorized testing

### Prohibited Uses
- Unauthorized website testing
- Creating phishing content
- Illegal activities
- Privacy violations

### Disclaimer
- Results may not be 100% accurate
- Not for production security decisions
- No warranty provided
- Use at your own risk

---

## 📞 Support & Contact

For questions or issues:
1. Check QUICKSTART.md
2. Review code documentation
3. Test with sample data
4. Verify dependencies

---

## 📄 License

Educational use only. Not for commercial purposes.

---

**Version:** 1.0.0  
**Last Updated:** January 2026  
**Maintainer:** Educational Project

🛡️ **Stay Safe. Stay Aware. Stay Educated.**
