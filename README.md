# 🛡️ Phishing Detection & Awareness Website

**Educational Cybersecurity Project**

A comprehensive web application for detecting phishing URLs and emails while educating users about cybersecurity threats.

## ⚠️ LEGAL DISCLAIMER

**FOR EDUCATIONAL PURPOSES ONLY**

This tool is designed for:
- ✅ Educational learning and research
- ✅ Cybersecurity awareness training
- ✅ Testing URLs with proper authorization
- ✅ Understanding phishing attack patterns

**PROHIBITED USES:**
- ❌ Unauthorized testing of third-party websites
- ❌ Creating or distributing phishing content
- ❌ Illegal activities or malicious intent
- ❌ Violating computer fraud and abuse laws

By using this application, you agree to use it responsibly and legally.

## 🎯 Features

### 1. User Authentication
- Secure registration and login
- Password hashing and session management
- User dashboard

### 2. URL Analysis Module
- Domain age verification
- HTTPS/SSL certificate checking
- Blacklist database comparison
- Real-time threat detection

### 3. Email Phishing Scanner
- Suspicious keyword detection
- Fake sender analysis
- Email header inspection

### 4. Machine Learning Detection
- Advanced feature extraction (30+ features)
- Phishing probability scoring
- Real-time prediction

### 5. Awareness & Training
- Phishing examples and case studies
- Interactive quizzes
- Safety tips and best practices

## 🚀 Installation

1. **Clone the repository**
```bash
cd "Phishing Detection & Awareness Website"
```

2. **Create virtual environment**
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Initialize database**
```bash
python init_db.py
```

5. **Run the application**
```bash
python app.py
```

6. **Access the website**
```
http://localhost:5000
```

## 📁 Project Structure

```
├── app.py                 # Main Flask application
├── models/                # Database models
├── ml_model/              # Machine learning components
├── static/                # CSS, JS, images
├── templates/             # HTML templates
├── utils/                 # Helper functions
└── requirements.txt       # Dependencies
```

## 🧪 Technology Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **Database**: SQLite
- **ML**: Scikit-learn
- **Security**: Werkzeug, Flask-Login

## 📊 ML Model Features

The model analyzes 30+ URL features including:
- URL length and structure
- Special character count
- Domain age
- SSL certificate validity
- Presence of IP address
- Suspicious keywords
- Redirect chains
- And more...

## 🎓 For Students

This project demonstrates:
- Web application development
- Machine learning integration
- Cybersecurity concepts
- Database management
- User authentication
- Ethical hacking awareness

## 📝 License

Educational use only. Not for commercial purposes.

## 🤝 Contributing

Contributions for educational improvements are welcome!

## 📧 Contact

For questions about this educational project, please create an issue.

---

**Remember: Use this tool ethically and legally. Cybersecurity education is about protection, not exploitation.**
