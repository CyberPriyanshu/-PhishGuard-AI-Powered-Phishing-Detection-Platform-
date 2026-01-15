# 🚀 Quick Start Guide - PhishGuard

## 📋 Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

## 🔧 Installation Steps

### 1. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 2. Initialize the Database
```bash
python init_db.py
```

This will:
- Create all database tables
- Add 12+ quiz questions
- Add 8+ safety tips
- Add phishing examples

### 3. Run the Application
```bash
python app.py
```

The application will start at: **http://localhost:5000**

## 🎯 First Steps

1. **Open your browser** and navigate to `http://localhost:5000`

2. **Create an account:**
   - Click "Sign Up" in the navigation
   - Fill in username, email, and password
   - Submit the registration form

3. **Login** with your credentials

4. **Try the features:**
   - **Scan URL:** Test with `https://google.com` (safe) or `http://suspicious-bank-login.tk` (phishing)
   - **Scan Email:** Analyze email content for phishing indicators
   - **Take Quiz:** Test your phishing detection knowledge
   - **Learn:** Visit the Awareness section for tips and examples

## 🧪 Sample Test Cases

### Safe URL Examples:
```
https://www.google.com
https://www.microsoft.com
https://github.com
```

### Suspicious URL Examples:
```
http://paypa1-secure.tk
http://192.168.1.1/login
http://amazon-deals-free.xyz
http://secure-bank-login-verify.ml
```

### Email Test Cases:

**Legitimate Email:**
- Sender: notifications@paypal.com
- Subject: Your PayPal Summary
- Body: "Hi John, Here's your monthly summary..."

**Phishing Email:**
- Sender: security@paypa1.com
- Subject: URGENT: Account Suspended
- Body: "Dear Customer, Click here immediately to verify..."

## 📊 Features Overview

| Module | Description | Key Features |
|--------|-------------|--------------|
| **Authentication** | User login system | Registration, Login, Dashboard |
| **URL Scanner** | Analyze website URLs | Domain age, HTTPS, Blacklist check |
| **Email Scanner** | Check email content | Keyword detection, Sender verification |
| **ML Detection** | AI-powered analysis | 30+ features, Probability scoring |
| **Awareness** | Education module | Tips, Examples, Quizzes |

## 🔍 How Detection Works

### URL Analysis
1. **Static Checks:**
   - HTTPS verification
   - Domain age (via WHOIS)
   - URL length and structure
   - Special character count
   - Suspicious keywords

2. **ML Prediction:**
   - Extracts 30+ features
   - Random Forest classification
   - Outputs phishing probability

### Email Analysis
- Suspicious keyword detection
- Sender domain verification
- Generic greeting detection
- Urgency tactic identification
- Link analysis

## 🛡️ Legal & Ethical Use

**⚠️ IMPORTANT:** This tool is for **educational purposes only**

✅ **Allowed Uses:**
- Learning about phishing detection
- Testing your own URLs/emails
- Educational research
- Cybersecurity training

❌ **Prohibited Uses:**
- Testing unauthorized websites
- Creating phishing content
- Illegal activities
- Malicious purposes

## 🐛 Troubleshooting

### Issue: Module not found
**Solution:**
```bash
pip install -r requirements.txt
```

### Issue: Database error
**Solution:**
```bash
# Delete the database file and reinitialize
rm phishing_detection.db  # Linux/Mac
del phishing_detection.db  # Windows
python init_db.py
```

### Issue: Port 5000 already in use
**Solution:** Edit `app.py` and change the port:
```python
app.run(debug=True, host='0.0.0.0', port=8080)
```

## 📚 Project Structure
```
Phishing Detection & Awareness Website/
├── app.py                 # Main Flask application
├── models.py             # Database models
├── utils.py              # URL/Email analyzers
├── ml_model.py           # Machine learning model
├── init_db.py            # Database initialization
├── requirements.txt      # Python dependencies
├── templates/            # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── dashboard.html
│   ├── scan_url.html
│   ├── scan_email.html
│   ├── awareness.html
│   ├── quiz.html
│   └── ...
├── ml_model/             # ML model files (auto-created)
└── README.md
```

## 🎓 Educational Value

This project demonstrates:
- **Web Development:** Flask, HTML/CSS, JavaScript
- **Machine Learning:** Feature engineering, classification
- **Cybersecurity:** Phishing detection, security awareness
- **Database Management:** SQLAlchemy, SQLite
- **User Authentication:** Password hashing, sessions

## 📝 Default Credentials

After initialization, you can create your own account. There are no default users - registration is required.

## 🔄 Updating the Application

To update quiz questions, safety tips, or examples:
1. Edit `init_db.py`
2. Delete the database file
3. Run `python init_db.py` again

## 💡 Tips for Best Results

1. **URLs:** Test both legitimate and suspicious-looking URLs
2. **Emails:** Try emails with different urgency levels and sender domains
3. **Quiz:** Take the quiz multiple times to improve your score
4. **Learning:** Review the Awareness section thoroughly

## 🤝 Contributing

This is an educational project. Feel free to:
- Add more quiz questions
- Improve ML model accuracy
- Enhance UI/UX
- Add new detection features

## 📧 Support

For questions or issues:
1. Check this guide
2. Review the code comments
3. Test with sample data
4. Verify all dependencies are installed

---

**Remember:** Use this tool responsibly and ethically. Cybersecurity knowledge should be used to protect, not to harm.

🛡️ **Stay Safe Online!**
