"""
Initialize database and populate with sample data
"""
from app import app, db
from models import User, Quiz, SafetyTip, PhishingExample
import json

def init_database():
    """Initialize database and create tables"""
    with app.app_context():
        # Drop all tables and recreate (for fresh start)
        print("Creating database tables...")
        db.create_all()
        print("✓ Tables created successfully")
        
        # Check if data already exists
        if Quiz.query.first():
            print("Database already populated!")
            return
        
        print("\nPopulating database with sample data...")
        
        # Add quiz questions
        quiz_questions = [
            {
                "question": "You receive an email from 'support@paypa1.com' asking you to verify your account. What should you do?",
                "option_a": "Click the link immediately",
                "option_b": "Reply with your password",
                "option_c": "Delete the email - it's phishing (domain is misspelled)",
                "option_d": "Forward it to friends",
                "correct_answer": "C",
                "explanation": "The domain 'paypa1.com' (with number 1) is not the official PayPal domain (paypal.com). This is a common phishing tactic.",
                "difficulty": "easy",
                "category": "email"
            },
            {
                "question": "Which of these is a red flag in an email?",
                "option_a": "Personalized greeting with your name",
                "option_b": "Generic greeting like 'Dear Customer'",
                "option_c": "Official company logo",
                "option_d": "Professional formatting",
                "correct_answer": "B",
                "explanation": "Generic greetings are common in phishing emails. Legitimate companies usually address you by name.",
                "difficulty": "easy",
                "category": "email"
            },
            {
                "question": "A URL shows 'https://secure-login-amazon.xyz'. Is this safe?",
                "option_a": "Yes, it has HTTPS",
                "option_b": "Yes, it mentions Amazon",
                "option_c": "No, the domain is not amazon.com",
                "option_d": "Yes, it says secure",
                "correct_answer": "C",
                "explanation": "HTTPS only encrypts the connection, it doesn't verify legitimacy. The actual domain is 'amazon.xyz', not amazon.com.",
                "difficulty": "medium",
                "category": "url"
            },
            {
                "question": "What does HTTPS guarantee?",
                "option_a": "The website is safe and legitimate",
                "option_b": "The connection is encrypted",
                "option_c": "The website is virus-free",
                "option_d": "The website is owned by a trusted company",
                "correct_answer": "B",
                "explanation": "HTTPS only means the connection is encrypted. Phishing sites can also have HTTPS certificates.",
                "difficulty": "medium",
                "category": "general"
            },
            {
                "question": "An email says 'Your account will be closed in 2 hours!' What is this tactic called?",
                "option_a": "Personalization",
                "option_b": "Creating urgency",
                "option_c": "Social proof",
                "option_d": "Authority",
                "correct_answer": "B",
                "explanation": "Phishers create urgency to pressure you into acting without thinking. Legitimate companies rarely threaten immediate account closure.",
                "difficulty": "easy",
                "category": "tactics"
            },
            {
                "question": "Which URL feature is most suspicious?",
                "option_a": "Long URL with many characters",
                "option_b": "URL containing an IP address (192.168.1.1)",
                "option_c": "URL with 'https' prefix",
                "option_d": "URL with '.com' extension",
                "correct_answer": "B",
                "explanation": "URLs with IP addresses instead of domain names are highly suspicious and often used in phishing attacks.",
                "difficulty": "medium",
                "category": "url"
            },
            {
                "question": "You win a prize from a contest you never entered. What should you do?",
                "option_a": "Claim it immediately",
                "option_b": "Provide your credit card for shipping",
                "option_c": "Delete the email - it's a scam",
                "option_d": "Share it on social media",
                "correct_answer": "C",
                "explanation": "Unexpected prize notifications are classic phishing scams. You can't win a contest you didn't enter.",
                "difficulty": "easy",
                "category": "scam"
            },
            {
                "question": "What should you check before clicking an email link?",
                "option_a": "The email subject line",
                "option_b": "The sender's profile picture",
                "option_c": "Hover over the link to see the actual URL",
                "option_d": "The time the email was sent",
                "correct_answer": "C",
                "explanation": "Always hover over links to see the actual destination URL before clicking. Display text can be misleading.",
                "difficulty": "easy",
                "category": "email"
            },
            {
                "question": "A website has a domain age of 3 days. What does this suggest?",
                "option_a": "It's a new startup",
                "option_b": "It might be a phishing site",
                "option_c": "It's definitely safe",
                "option_d": "Nothing significant",
                "correct_answer": "B",
                "explanation": "Very new domains are suspicious because phishers often create fresh domains for their attacks.",
                "difficulty": "medium",
                "category": "url"
            },
            {
                "question": "Which is the best practice when receiving a suspicious email?",
                "option_a": "Click to unsubscribe",
                "option_b": "Reply asking if it's legitimate",
                "option_c": "Contact the company directly using official contact info",
                "option_d": "Download attachments to check content",
                "correct_answer": "C",
                "explanation": "Always verify directly with the company using official contact information from their website, not from the email.",
                "difficulty": "easy",
                "category": "best-practice"
            },
            {
                "question": "An email from 'admin@company-verify.tk' asks for password reset. What's wrong?",
                "option_a": "Nothing, .tk is a valid domain",
                "option_b": "The .tk extension is often used by phishers",
                "option_c": "Admin emails are always safe",
                "option_d": "Password resets are always legitimate",
                "correct_answer": "B",
                "explanation": "Extensions like .tk, .ml, .ga are free and commonly used by phishers. Be very cautious with these domains.",
                "difficulty": "hard",
                "category": "url"
            },
            {
                "question": "What is 'spear phishing'?",
                "option_a": "Phishing using email attachments",
                "option_b": "Targeted phishing against specific individuals",
                "option_c": "Phishing through phone calls",
                "option_d": "Automated mass phishing emails",
                "correct_answer": "B",
                "explanation": "Spear phishing is a targeted attack customized for specific individuals or organizations, making it more convincing.",
                "difficulty": "hard",
                "category": "terminology"
            },
        ]
        
        for q in quiz_questions:
            quiz = Quiz(**q)
            db.session.add(quiz)
        
        print("✓ Added", len(quiz_questions), "quiz questions")
        
        # Add safety tips
        safety_tips = [
            {
                "title": "Always Verify HTTPS",
                "content": "Look for the padlock icon and HTTPS in the URL before entering sensitive information. However, remember that HTTPS alone doesn't guarantee the site is legitimate - phishing sites can also have SSL certificates.",
                "category": "browsing",
                "icon": "lock",
                "priority": 10
            },
            {
                "title": "Check Sender Email Carefully",
                "content": "Examine the sender's email address closely. Phishers often use addresses that look similar to legitimate ones (e.g., 'paypa1.com' instead of 'paypal.com'). Don't trust the display name alone.",
                "category": "email",
                "icon": "envelope",
                "priority": 10
            },
            {
                "title": "Hover Over Links",
                "content": "Before clicking any link in an email, hover your mouse over it to see the actual destination URL. If it doesn't match the expected website or looks suspicious, don't click it.",
                "category": "email",
                "icon": "mouse-pointer",
                "priority": 9
            },
            {
                "title": "Use Strong, Unique Passwords",
                "content": "Create strong passwords using a combination of uppercase, lowercase, numbers, and symbols. Never reuse passwords across different accounts. Consider using a password manager.",
                "category": "passwords",
                "icon": "key",
                "priority": 8
            },
            {
                "title": "Enable Two-Factor Authentication",
                "content": "Whenever possible, enable 2FA on your accounts. This adds an extra layer of security even if your password is compromised. Use authenticator apps rather than SMS when possible.",
                "category": "security",
                "icon": "shield-alt",
                "priority": 9
            },
            {
                "title": "Be Skeptical of Urgency",
                "content": "Phishing emails often create a sense of urgency ('Act now!', 'Account will be closed!'). Legitimate companies rarely pressure you with immediate deadlines. Take time to verify.",
                "category": "awareness",
                "icon": "exclamation-triangle",
                "priority": 8
            },
            {
                "title": "Verify Independently",
                "content": "If you receive a suspicious request, contact the company directly using official contact information from their website (not from the email). Don't use phone numbers or links provided in suspicious emails.",
                "category": "verification",
                "icon": "phone",
                "priority": 7
            },
            {
                "title": "Keep Software Updated",
                "content": "Regularly update your operating system, browser, and security software. Updates often include patches for security vulnerabilities that could be exploited by attackers.",
                "category": "security",
                "icon": "sync",
                "priority": 6
            },
        ]
        
        for tip in safety_tips:
            safety = SafetyTip(**tip)
            db.session.add(safety)
        
        print("✓ Added", len(safety_tips), "safety tips")
        
        # Add phishing examples
        phishing_examples = [
            {
                "title": "Fake Bank Security Alert",
                "category": "email",
                "example_text": "From: security@bank-of-america-secure.com\nSubject: URGENT: Suspicious Activity Detected\n\nDear Valued Customer,\n\nWe have detected unusual activity on your account. Please verify your identity immediately by clicking the link below or your account will be suspended within 24 hours.\n\n[Verify Account Now]\n\nBank of America Security Team",
                "explanation": "This is a phishing attempt. Notice the suspicious domain (bank-of-america-secure.com), generic greeting, urgency tactics, and threat of account suspension.",
                "warning_signs": json.dumps([
                    "Misspelled or suspicious domain",
                    "Generic greeting ('Dear Valued Customer')",
                    "Creates urgency and fear",
                    "Threatens account suspension",
                    "Requests immediate action"
                ]),
                "is_phishing": True
            },
            {
                "title": "Fake Package Delivery",
                "category": "email",
                "example_text": "From: delivery@fedx-tracking.xyz\nSubject: Failed Delivery Attempt\n\nYour package delivery failed. Click here to reschedule:\nhttp://fedx-tracking.xyz/redelivery?id=123456\n\nTracking: 1Z9999W99999999999",
                "explanation": "Classic phishing using fake delivery notifications. The domain 'fedx-tracking.xyz' is not FedEx's official domain (fedex.com).",
                "warning_signs": json.dumps([
                    "Wrong domain (fedx instead of fedex)",
                    "Suspicious .xyz extension",
                    "Unexpected delivery notification",
                    "Generic tracking number"
                ]),
                "is_phishing": True
            },
            {
                "title": "Legitimate PayPal Email",
                "category": "email",
                "example_text": "From: service@paypal.com\nSubject: Your PayPal Summary\n\nHi John Smith,\n\nHere's your PayPal summary for March 2026. You can view your complete account activity by logging into your account at paypal.com.\n\nTotal Sent: $250.00\nTotal Received: $180.00\n\nThank you for using PayPal.",
                "explanation": "This is a legitimate PayPal email. Notice the official domain (paypal.com), personalized greeting with actual name, no urgent requests, and informational content only.",
                "warning_signs": json.dumps([
                    "Official PayPal domain",
                    "Personalized greeting with name",
                    "No urgent action required",
                    "No requests for sensitive information",
                    "Professional and clear communication"
                ]),
                "is_phishing": False
            },
        ]
        
        for example in phishing_examples:
            phish_ex = PhishingExample(**example)
            db.session.add(phish_ex)
        
        print("✓ Added", len(phishing_examples), "phishing examples")
        
        # Commit all changes
        db.session.commit()
        print("\n✅ Database initialization complete!")
        print("\nYou can now run the application with: python app.py")

if __name__ == '__main__':
    init_database()
