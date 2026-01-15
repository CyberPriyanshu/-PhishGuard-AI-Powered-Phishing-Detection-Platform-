# 🎨 SYSTEM ARCHITECTURE DIAGRAMS

## Overview Diagram
```
┌─────────────────────────────────────────────────────────────────┐
│                        USER INTERFACE                           │
│                   (Web Browser - Port 5000)                     │
│                                                                 │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────────┐  │
│  │   Home   │  │ Register │  │  Login   │  │  Dashboard   │  │
│  └──────────┘  └──────────┘  └──────────┘  └──────────────┘  │
│                                                                 │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────────┐  │
│  │ Scan URL │  │  Email   │  │Awareness │  │     Quiz     │  │
│  └──────────┘  └──────────┘  └──────────┘  └──────────────┘  │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                   HTTP Requests
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                    FLASK WEB SERVER (Python)                    │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                     ROUTE HANDLERS                       │  │
│  │  /register  /login  /scan-url  /scan-email  /quiz       │  │
│  │  /dashboard  /awareness  /history  /submit-quiz         │  │
│  └──────────────────────────────────────────────────────────┘  │
│                           │                                     │
│                           ▼                                     │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                 BUSINESS LOGIC LAYER                     │  │
│  │                                                          │  │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │  │
│  │  │ Auth Manager │  │  Analyzers   │  │  ML Engine   │  │  │
│  │  │ (Flask-Login)│  │  (utils.py)  │  │(ml_model.py) │  │  │
│  │  └──────────────┘  └──────────────┘  └──────────────┘  │  │
│  └──────────────────────────────────────────────────────────┘  │
│                           │                                     │
│                           ▼                                     │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                    DATA ACCESS LAYER                     │  │
│  │               (SQLAlchemy ORM - models.py)               │  │
│  └──────────────────────────────────────────────────────────┘  │
└─────────────────────────────┬───────────────────────────────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │  SQLite Database │
                    │ (phishing_det.db)│
                    │                  │
                    │  6 Tables:       │
                    │  - User          │
                    │  - ScanHistory   │
                    │  - Quiz          │
                    │  - QuizScore     │
                    │  - PhishingEx    │
                    │  - SafetyTip     │
                    └──────────────────┘
```

---

## Request Flow - URL Scanning
```
┌─────────┐
│  USER   │
│ Browser │
└────┬────┘
     │ 1. Submit URL: "http://suspicious-site.tk"
     ▼
┌──────────────┐
│ Flask Route  │
│ /scan-url    │
└──────┬───────┘
       │ 2. Receive request
       ▼
┌──────────────────┐         ┌─────────────────┐
│  URL Analyzer    │ 3a.     │   ML Model      │ 3b.
│  (Static Check)  ├────────→│  (Prediction)   │
│                  │         │                 │
│ • HTTPS Check    │         │ • Extract 30+   │
│ • Domain Age     │         │   features      │
│ • Blacklist      │         │ • RF Predict    │
│ • URL Structure  │         │ • Probability   │
└────────┬─────────┘         └────────┬────────┘
         │                            │
         │ 4a. Static Score: -15     │ 4b. Phishing Prob: 87%
         └────────────┬───────────────┘
                      ▼
              ┌──────────────┐
              │ Combine      │
              │ Results      │
              │              │
              │ Final: PHISH │
              └──────┬───────┘
                     │ 5. Store in DB
                     ▼
              ┌──────────────┐
              │ ScanHistory  │
              │   Table      │
              └──────┬───────┘
                     │ 6. Return result
                     ▼
              ┌──────────────┐
              │ HTML Template│
              │ (scan_url)   │
              └──────┬───────┘
                     │ 7. Render with results
                     ▼
              ┌──────────────┐
              │   Browser    │
              │ Show Results │
              └──────────────┘
```

---

## ML Model Pipeline
```
INPUT URL: "http://paypa1-verify.tk/login"
    │
    ▼
┌───────────────────────────────────────┐
│    FEATURE EXTRACTION (30+ features)  │
│                                       │
│  Length Features:                     │
│  ├─ url_length = 36                   │
│  ├─ domain_length = 15                │
│  ├─ path_length = 6                   │
│  └─ ...                               │
│                                       │
│  Character Features:                  │
│  ├─ dot_count = 2                     │
│  ├─ hyphen_count = 1                  │
│  ├─ slash_count = 3                   │
│  └─ ...                               │
│                                       │
│  Structure Features:                  │
│  ├─ has_https = 0 (HTTP only)         │
│  ├─ has_ip = 0                        │
│  ├─ subdomain_count = 0               │
│  └─ ...                               │
│                                       │
│  Domain Features:                     │
│  ├─ suspicious_tld = 1 (.tk)          │
│  ├─ suspicious_keywords = 2           │
│  └─ ...                               │
└───────────────┬───────────────────────┘
                │
                ▼
        ┌──────────────┐
        │ StandardScaler│
        │  Normalize   │
        └──────┬───────┘
               │
               ▼
    ┌──────────────────────┐
    │  Random Forest       │
    │  Classifier          │
    │                      │
    │  100 Decision Trees  │
    │  Max Depth: 10       │
    │                      │
    │  Vote:               │
    │  └─ Phishing: 92     │
    │  └─ Legit: 8         │
    └──────┬───────────────┘
           │
           ▼
    OUTPUT:
    {
      "result": "phishing",
      "probability": 92.0,
      "confidence": 92.0,
      "risk_level": "High Risk"
    }
```

---

## Database Schema
```
┌──────────────────────────────────────────┐
│                  USER                    │
├──────────────────────────────────────────┤
│ PK │ id            INTEGER              │
│    │ username      VARCHAR(80) UNIQUE   │
│    │ email         VARCHAR(120) UNIQUE  │
│    │ password_hash VARCHAR(200)         │
│    │ created_at    DATETIME             │
└────┬─────────────────────────────────────┘
     │ 1
     │ has many
     │ *
┌────┴─────────────────────────────────────┐
│            SCAN_HISTORY                  │
├──────────────────────────────────────────┤
│ PK │ id                INTEGER           │
│ FK │ user_id           INTEGER           │
│    │ scan_type         VARCHAR(20)       │
│    │ input_data        TEXT              │
│    │ result            VARCHAR(20)       │
│    │ confidence_score  FLOAT             │
│    │ details           TEXT (JSON)       │
│    │ timestamp         DATETIME          │
└──────────────────────────────────────────┘

┌──────────────────────────────────────────┐
│                  QUIZ                    │
├──────────────────────────────────────────┤
│ PK │ id                INTEGER           │
│    │ question          TEXT              │
│    │ option_a          VARCHAR(200)      │
│    │ option_b          VARCHAR(200)      │
│    │ option_c          VARCHAR(200)      │
│    │ option_d          VARCHAR(200)      │
│    │ correct_answer    CHAR(1)           │
│    │ explanation       TEXT              │
│    │ difficulty        VARCHAR(20)       │
│    │ category          VARCHAR(50)       │
└──────────────────────────────────────────┘
     │ 1
     │ answered by
     │ *
┌────┴─────────────────────────────────────┐
│            QUIZ_SCORE                    │
├──────────────────────────────────────────┤
│ PK │ id                INTEGER           │
│ FK │ user_id           INTEGER           │
│    │ score             INTEGER           │
│    │ total_questions   INTEGER           │
│    │ percentage        FLOAT             │
│    │ time_taken        INTEGER           │
│    │ timestamp         DATETIME          │
└──────────────────────────────────────────┘

┌──────────────────────────────────────────┐
│          PHISHING_EXAMPLE                │
├──────────────────────────────────────────┤
│ PK │ id                INTEGER           │
│    │ title             VARCHAR(200)      │
│    │ category          VARCHAR(50)       │
│    │ example_text      TEXT              │
│    │ explanation       TEXT              │
│    │ warning_signs     TEXT (JSON)       │
│    │ is_phishing       BOOLEAN           │
│    │ created_at        DATETIME          │
└──────────────────────────────────────────┘

┌──────────────────────────────────────────┐
│             SAFETY_TIP                   │
├──────────────────────────────────────────┤
│ PK │ id                INTEGER           │
│    │ title             VARCHAR(200)      │
│    │ content           TEXT              │
│    │ category          VARCHAR(50)       │
│    │ icon              VARCHAR(50)       │
│    │ priority          INTEGER           │
└──────────────────────────────────────────┘
```

---

## Module Interaction Diagram
```
┌─────────────────────────────────────────────────────────┐
│                    MODULE 1: AUTH                       │
│  ┌─────────┐  ┌─────────┐  ┌──────────┐              │
│  │Register │→ │  Login  │→ │Dashboard │               │
│  └─────────┘  └─────────┘  └──────────┘              │
│                      │                                  │
│                      ▼ (Authenticated User)            │
└──────────────────────┬──────────────────────────────────┘
                       │
        ┌──────────────┼──────────────┬───────────┐
        │              │              │           │
        ▼              ▼              ▼           ▼
┌───────────┐  ┌───────────┐  ┌───────────┐  ┌───────────┐
│ MODULE 2  │  │ MODULE 3  │  │ MODULE 4  │  │ MODULE 5  │
│           │  │           │  │           │  │           │
│URL Scanner│  │  Email    │  │ ML Model  │  │Awareness  │
│           │  │ Scanner   │  │ (Behind)  │  │ & Quiz    │
└─────┬─────┘  └─────┬─────┘  └─────┬─────┘  └─────┬─────┘
      │              │              │              │
      └──────────────┴──────────────┴──────────────┘
                     │
                     ▼
            ┌────────────────┐
            │  ScanHistory   │
            │   Database     │
            └────────────────┘
```

---

## File Structure Tree
```
Phishing Detection & Awareness Website/
│
├── 📜 Core Python Files
│   ├── app.py                    # Main Flask application
│   ├── models.py                 # Database models (SQLAlchemy)
│   ├── utils.py                  # URL & Email analyzers
│   ├── ml_model.py               # Machine learning model
│   └── init_db.py                # Database initialization
│
├── 📋 Configuration Files
│   ├── requirements.txt          # Python dependencies
│   ├── .env                      # Environment variables
│   ├── .gitignore                # Git ignore rules
│   ├── run.bat                   # Windows setup script
│   └── run.sh                    # Linux/Mac setup script
│
├── 📚 Documentation
│   ├── README.md                 # Main overview
│   ├── QUICKSTART.md            # Quick start guide
│   ├── DOCUMENTATION.md         # Technical documentation
│   ├── SETUP_INSTRUCTIONS.md   # Detailed setup
│   ├── PROJECT_SUMMARY.md       # Complete summary
│   └── ARCHITECTURE.md          # This file
│
├── 🎨 Frontend (templates/)
│   ├── base.html                # Base template
│   ├── index.html               # Landing page
│   ├── register.html            # User registration
│   ├── login.html               # User login
│   ├── dashboard.html           # User dashboard
│   ├── scan_url.html            # URL scanner
│   ├── scan_email.html          # Email scanner
│   ├── awareness.html           # Education module
│   ├── quiz.html                # Interactive quiz
│   ├── history.html             # Scan history
│   ├── about.html               # About page
│   ├── terms.html               # Terms of service
│   ├── 404.html                 # 404 error
│   └── 500.html                 # 500 error
│
├── 🤖 ML Model (ml_model/) - Auto-created
│   ├── phishing_model.joblib    # Trained RF model
│   └── scaler.joblib            # Feature scaler
│
└── 🗄️ Database (instance/) - Auto-created
    └── phishing_detection.db    # SQLite database
```

---

## Technology Integration Map
```
                    ┌─────────────┐
                    │   Browser   │
                    │ (HTML/CSS/JS)│
                    └──────┬──────┘
                           │
                    Bootstrap 5.3
                    Font Awesome
                           │
                           ▼
                    ┌─────────────┐
                    │    Flask    │
                    │   Routes    │
                    └──────┬──────┘
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
        ▼                  ▼                  ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│ Flask-Login  │  │   Analyzers  │  │   ML Model   │
│              │  │              │  │              │
│ - Auth       │  │ - URL Check  │  │ - Sklearn    │
│ - Sessions   │  │ - Email Scan │  │ - Pandas     │
│ - User Mgmt  │  │ - WHOIS      │  │ - NumPy      │
└──────────────┘  └──────────────┘  └──────┬───────┘
        │                  │                │
        └──────────────────┼────────────────┘
                           │
                           ▼
                    ┌─────────────┐
                    │ SQLAlchemy  │
                    │     ORM     │
                    └──────┬──────┘
                           │
                           ▼
                    ┌─────────────┐
                    │   SQLite    │
                    │  Database   │
                    └─────────────┘
```

---

## Data Flow - Complete Scan
```
1. USER ACTION
   └→ Enter URL: "http://paypa1.com"
   
2. FLASK RECEIVES
   └→ POST /scan-url
   
3. STATIC ANALYSIS (utils.py)
   ├→ HTTPS: No (-10 points)
   ├→ Domain: paypa1.com (suspicious keyword)
   ├→ TLD: .com (OK)
   ├→ Length: 19 chars (OK)
   └→ Score: -15 (SUSPICIOUS)
   
4. ML ANALYSIS (ml_model.py)
   ├→ Extract features [30+]
   ├→ Normalize with scaler
   ├→ Predict with RF model
   └→ Probability: 85% phishing
   
5. COMBINE RESULTS
   └→ Final: PHISHING (both agree)
   
6. SAVE TO DATABASE
   └→ ScanHistory table
   
7. RENDER RESPONSE
   ├→ Load scan_url.html template
   ├→ Inject results data
   └→ Color-code as DANGER (red)
   
8. DISPLAY TO USER
   ├→ Show static analysis details
   ├→ Show ML prediction
   ├→ Show recommendations
   └→ Save to history
```

---

## Security Architecture
```
┌─────────────────────────────────────────┐
│          USER INPUT                     │
└────────────┬────────────────────────────┘
             │
             ▼
    ┌────────────────┐
    │  Validation    │
    │  Layer         │
    │                │
    │  - URL Format  │
    │  - Email Valid │
    │  - SQL Inject  │
    │  - XSS Prevent │
    └────────┬───────┘
             │
             ▼
    ┌────────────────┐
    │ Authentication │
    │  Layer         │
    │                │
    │  - Login Req   │
    │  - Session Chk │
    │  - CSRF Token  │
    └────────┬───────┘
             │
             ▼
    ┌────────────────┐
    │  Processing    │
    │  Layer         │
    │                │
    │  - Safe Ops    │
    │  - ORM Queries │
    │  - Sanitized   │
    └────────┬───────┘
             │
             ▼
    ┌────────────────┐
    │   Storage      │
    │   Layer        │
    │                │
    │  - Hash Pass   │
    │  - Encrypted   │
    │  - Protected   │
    └────────────────┘
```

---

**End of Architecture Diagrams**
