# 🚀 SETUP INSTRUCTIONS - PhishGuard

## Quick Start (Recommended)

### For Windows Users:
1. **Double-click** `run.bat` file
2. Wait for automatic setup to complete
3. Browser will show: `http://localhost:5000`
4. Create an account and start using!

### For Linux/Mac Users:
1. Open Terminal in project folder
2. Run: `chmod +x run.sh && ./run.sh`
3. Access: `http://localhost:5000`

---

## Manual Setup (If automated script doesn't work)

### Step 1: Install Dependencies
```bash
# Windows
py -m pip install -r requirements.txt

# Linux/Mac
pip3 install -r requirements.txt
```

### Step 2: Initialize Database
```bash
# Windows
py init_db.py

# Linux/Mac
python3 init_db.py
```

### Step 3: Run Application
```bash
# Windows
py app.py

# Linux/Mac
python3 app.py
```

### Step 4: Access Website
Open browser and go to: **http://localhost:5000**

---

## First Time Usage

### 1. Create Account
- Click "Sign Up" button
- Enter username, email, password
- Click "Create Account"

### 2. Login
- Enter your username and password
- Click "Login"

### 3. Start Using Features

#### A) Scan a URL
1. Click "Scan URL" in navigation
2. Enter any website URL
3. Click "Scan URL"
4. View detailed analysis

**Try these examples:**
```
Safe: https://www.google.com
Safe: https://github.com
Suspicious: http://secure-bank-login.tk
```

#### B) Scan an Email
1. Click "Scan Email"
2. Fill in sender details and email content
3. Click "Analyze Email"
4. See phishing indicators

**Try this example:**
```
Sender Name: PayPal Support
Sender Email: security@paypa1.com
Subject: URGENT: Account Suspended
Body: Dear Customer, Your account will be closed. Click here immediately to verify.
```

#### C) Take a Quiz
1. Click "Quiz" in navigation
2. Answer 10 multiple choice questions
3. Submit and see your score

#### D) Learn More
1. Click "Awareness"
2. Read safety tips
3. Study phishing examples
4. Compare real vs fake emails

---

## 📁 Project Files Overview

```
Phishing Detection & Awareness Website/
│
├── 📄 app.py                    # Main application (START HERE)
├── 📄 models.py                 # Database models
├── 📄 utils.py                  # URL/Email analyzers
├── 📄 ml_model.py               # Machine learning model
├── 📄 init_db.py                # Database setup
│
├── 📄 requirements.txt          # Python packages needed
├── 📄 .env                      # Configuration (create this)
├── 📄 .gitignore                # Git ignore rules
│
├── 📜 README.md                 # Project overview
├── 📜 QUICKSTART.md            # Quick reference guide
├── 📜 DOCUMENTATION.md         # Detailed documentation
├── 📜 SETUP_INSTRUCTIONS.md    # This file
│
├── 🚀 run.bat                   # Windows auto-setup
├── 🚀 run.sh                    # Linux/Mac auto-setup
│
├── 📁 templates/                # HTML files
│   ├── base.html               # Main template
│   ├── index.html              # Home page
│   ├── register.html           # Sign up
│   ├── login.html              # Login
│   ├── dashboard.html          # User dashboard
│   ├── scan_url.html           # URL scanner
│   ├── scan_email.html         # Email scanner
│   ├── awareness.html          # Education module
│   ├── quiz.html               # Interactive quiz
│   ├── history.html            # Scan history
│   ├── about.html              # About page
│   ├── terms.html              # Terms of service
│   ├── 404.html                # Error page
│   └── 500.html                # Error page
│
├── 📁 ml_model/                 # ML model files (auto-created)
│   ├── phishing_model.joblib   # Trained model
│   └── scaler.joblib           # Feature scaler
│
└── 📁 instance/                 # Database (auto-created)
    └── phishing_detection.db   # SQLite database
```

---

## ⚙️ Configuration

### Environment Variables (.env file)
```env
SECRET_KEY=your-secret-key-change-in-production
DATABASE_URI=sqlite:///phishing_detection.db
FLASK_ENV=development
FLASK_DEBUG=True
```

**Important:** Change `SECRET_KEY` in production!

---

## 🐛 Troubleshooting

### Problem: "Python not found"
**Solution:**
- Install Python 3.8+ from [python.org](https://python.org)
- Make sure to check "Add Python to PATH" during installation
- Restart terminal/command prompt

### Problem: "Module not found"
**Solution:**
```bash
py -m pip install -r requirements.txt
```

### Problem: "Database error"
**Solution:**
```bash
# Delete database and reinitialize
del phishing_detection.db  # Windows
rm phishing_detection.db   # Linux/Mac

py init_db.py
```

### Problem: "Port 5000 already in use"
**Solution:**
Edit `app.py`, line at the bottom:
```python
app.run(debug=True, host='0.0.0.0', port=8080)  # Change to 8080
```

### Problem: "pip install fails"
**Solution:**
```bash
# Upgrade pip first
py -m pip install --upgrade pip

# Then install requirements
py -m pip install -r requirements.txt
```

---

## 🎯 Testing the Application

### Test URLs (Use these in URL Scanner)

**Safe URLs:**
```
https://www.google.com
https://www.microsoft.com
https://github.com
https://www.wikipedia.org
```

**Suspicious URLs:**
```
http://secure-login.tk
http://192.168.1.1/bank
http://paypal-verify.xyz
http://amazon-prize-winner.ml
```

### Test Email (Use in Email Scanner)

**Legitimate Email:**
```
Sender Name: Google Security
Sender Email: no-reply@google.com
Subject: Security alert for your account
Body: Hi John, We noticed a new sign-in to your Google Account. If this was you, you don't need to do anything.
```

**Phishing Email:**
```
Sender Name: PayPal Support
Sender Email: support@paypa1.com
Subject: URGENT: Verify your account immediately
Body: Dear Customer, We detected suspicious activity. Click here NOW to verify your account or it will be permanently suspended in 24 hours!
```

---

## 📊 Expected Results

### URL Scanner Results
- **Analysis Time:** 1-3 seconds
- **Static Analysis:** HTTPS check, domain age, URL structure
- **ML Analysis:** Phishing probability percentage
- **Final Verdict:** Safe / Suspicious / Phishing
- **Recommendations:** Actionable security advice

### Email Scanner Results
- **Red Flags:** Listed suspicious indicators
- **Keyword Detection:** Highlighted dangerous words
- **Sender Verification:** Domain mismatch check
- **Risk Level:** Low / Medium / High
- **Safety Tips:** What to do next

### Quiz Results
- **Score:** X out of 10
- **Percentage:** 0-100%
- **Feedback:**
  - 90-100%: "Excellent! Phishing Expert"
  - 70-89%: "Great job! Good awareness"
  - 50-69%: "Not bad! Keep learning"
  - Below 50%: "Review awareness training"

---

## 🔒 Security Notes

### For Educational Use Only
⚠️ **IMPORTANT:**
- This is a learning tool, not a production security system
- Always verify results independently
- Don't rely solely on this tool for security decisions
- Use responsibly and legally

### Data Privacy
- URLs and emails you scan are stored in local database
- No data is sent to external servers (except WHOIS lookups)
- Your data remains on your computer
- You can delete the database file anytime

### Legal Compliance
✅ **Allowed:**
- Testing your own URLs and emails
- Educational learning
- Authorized research
- Cybersecurity training

❌ **Prohibited:**
- Testing third-party websites without permission
- Creating phishing content
- Illegal activities
- Unauthorized access attempts

---

## 🎓 Learning Path

### Beginner
1. ✅ Complete user registration
2. ✅ Scan 5 safe URLs
3. ✅ Scan 5 suspicious URLs
4. ✅ Read all safety tips
5. ✅ Take the quiz (aim for 70%+)

### Intermediate
1. ✅ Analyze email examples
2. ✅ Compare real vs fake emails
3. ✅ Study phishing red flags
4. ✅ Retake quiz (aim for 90%+)
5. ✅ Review scan history patterns

### Advanced
1. ✅ Understand ML model features
2. ✅ Analyze false positives/negatives
3. ✅ Create test cases
4. ✅ Read full documentation
5. ✅ Contribute improvements

---

## 📚 Additional Resources

### Documentation Files
- **README.md** - Project overview and features
- **QUICKSTART.md** - Quick reference guide
- **DOCUMENTATION.md** - Complete technical documentation
- **SETUP_INSTRUCTIONS.md** - This file

### External Resources
- [OWASP Phishing Guide](https://owasp.org/)
- [Anti-Phishing Working Group](https://apwg.org/)
- [Google Safe Browsing](https://safebrowsing.google.com/)

---

## 🆘 Getting Help

### If you encounter issues:

1. **Check this file** - Most common problems are covered
2. **Review QUICKSTART.md** - Quick solutions
3. **Check DOCUMENTATION.md** - Detailed explanations
4. **Verify Python installation** - `py --version`
5. **Reinstall dependencies** - `py -m pip install -r requirements.txt`
6. **Reinitialize database** - `py init_db.py`

### Common Questions

**Q: Can I use this for my college project?**
A: Yes! This is an educational project perfect for college/university submissions.

**Q: Is the ML model accurate?**
A: Training accuracy is ~95%, real-world ~85-90%. Not 100% reliable - for educational purposes.

**Q: Can I add more quiz questions?**
A: Yes! Edit `init_db.py` and add questions to the `quiz_questions` list.

**Q: Can I modify the UI?**
A: Absolutely! Edit the HTML files in `templates/` folder.

**Q: Where is data stored?**
A: In `phishing_detection.db` file in your project folder.

---

## ✅ Final Checklist

Before running the application, ensure:

- [ ] Python 3.8+ installed (`py --version`)
- [ ] All dependencies installed (`pip install -r requirements.txt`)
- [ ] Database initialized (`py init_db.py`)
- [ ] No port conflicts (port 5000 available)
- [ ] Internet connection (for WHOIS lookups)

**Ready to start?**

```bash
py app.py
```

Then open: **http://localhost:5000**

---

## 🎉 Success Indicators

You'll know everything works when:

1. ✅ Application starts without errors
2. ✅ Browser shows PhishGuard homepage
3. ✅ You can create an account
4. ✅ You can login successfully
5. ✅ Dashboard shows your statistics
6. ✅ URL scanner returns results
7. ✅ Email scanner analyzes content
8. ✅ Quiz loads with questions
9. ✅ Awareness page displays tips

**Congratulations! You're ready to learn about phishing detection! 🎓🛡️**

---

**Last Updated:** January 2026  
**Project Version:** 1.0.0  
**For:** Educational Purposes Only

🛡️ Stay Safe. Stay Aware. Stay Educated.
