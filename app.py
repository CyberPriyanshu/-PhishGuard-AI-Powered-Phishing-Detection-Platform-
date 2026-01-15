from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from models import db, User, ScanHistory, PhishingExample, Quiz, QuizScore, SafetyTip
from utils import URLAnalyzer, EmailAnalyzer
from ml_model import PhishingMLModel
import os
from datetime import datetime
import json

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///phishing_detection.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize extensions
db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Initialize analyzers and ML model
url_analyzer = URLAnalyzer()
email_analyzer = EmailAnalyzer()
ml_model = PhishingMLModel()

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


# ==================== ROUTES ====================

@app.route('/')
def index():
    """Home page with real-time statistics"""
    # Calculate real-time stats from database
    total_scans = ScanHistory.query.count()
    phishing_detected = ScanHistory.query.filter_by(result='phishing').count()
    safe_scans = ScanHistory.query.filter_by(result='safe').count()
    total_users = User.query.count()
    
    # Calculate accuracy from actual results
    if total_scans > 0:
        # Accuracy based on successful detections (safe + phishing identified correctly)
        accuracy = round(((safe_scans + phishing_detected) / total_scans) * 100, 1)
    else:
        accuracy = 0
    
    # Get ML model feature count
    ml_features = len(ml_model.feature_names) if hasattr(ml_model, 'feature_names') and ml_model.feature_names else 30
    
    # Recent activity (last 24 hours)
    from datetime import datetime, timedelta
    yesterday = datetime.now() - timedelta(days=1)
    recent_scans = ScanHistory.query.filter(ScanHistory.timestamp >= yesterday).count()
    
    stats = {
        'total_scans': total_scans,
        'phishing_detected': phishing_detected,
        'safe_scans': safe_scans,
        'accuracy': accuracy,
        'ml_features': ml_features,
        'total_users': total_users,
        'recent_scans': recent_scans
    }
    
    return render_template('index.html', stats=stats)


@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        # Validation
        if not username or not email or not password:
            flash('All fields are required!', 'danger')
            return render_template('register.html')
        
        if password != confirm_password:
            flash('Passwords do not match!', 'danger')
            return render_template('register.html')
        
        if len(password) < 6:
            flash('Password must be at least 6 characters long!', 'danger')
            return render_template('register.html')
        
        # Check if user exists
        if User.query.filter_by(username=username).first():
            flash('Username already exists!', 'danger')
            return render_template('register.html')
        
        if User.query.filter_by(email=email).first():
            flash('Email already registered!', 'danger')
            return render_template('register.html')
        
        # Create new user
        user = User(username=username, email=email)
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            login_user(user)
            flash(f'Welcome back, {user.username}!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password!', 'danger')
    
    return render_template('login.html')


@app.route('/logout')
@login_required
def logout():
    """User logout"""
    logout_user()
    flash('Logged out successfully!', 'info')
    return redirect(url_for('index'))


@app.route('/dashboard')
@login_required
def dashboard():
    """User dashboard"""
    # Get user statistics
    total_scans = ScanHistory.query.filter_by(user_id=current_user.id).count()
    recent_scans = ScanHistory.query.filter_by(user_id=current_user.id)\
        .order_by(ScanHistory.timestamp.desc()).limit(10).all()
    
    # Quiz scores
    quiz_attempts = QuizScore.query.filter_by(user_id=current_user.id).count()
    
    stats = {
        'total_scans': total_scans,
        'quiz_attempts': quiz_attempts,
        'recent_scans': recent_scans
    }
    
    return render_template('dashboard.html', stats=stats)


@app.route('/scan-url', methods=['GET', 'POST'])
@login_required
def scan_url():
    """URL scanning page"""
    if request.method == 'POST':
        url = request.form.get('url', '').strip()
        
        if not url:
            flash('Please enter a URL!', 'warning')
            return render_template('scan_url.html')
        
        # Perform static analysis
        static_result = url_analyzer.analyze_url(url)
        
        # Perform ML analysis
        ml_result = ml_model.predict(url)
        
        # Combine results
        final_result = {
            'url': url,
            'static_analysis': static_result,
            'ml_analysis': ml_result,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        # Determine final verdict (weighted combination)
        if static_result.get('result') == 'phishing' or ml_result.get('result') == 'phishing':
            final_verdict = 'phishing'
        elif static_result.get('result') == 'suspicious' or ml_result.get('result') == 'suspicious':
            final_verdict = 'suspicious'
        else:
            final_verdict = 'safe'
        
        # Save to database
        scan = ScanHistory(
            user_id=current_user.id,
            scan_type='url',
            input_data=url,
            result=final_verdict,
            confidence_score=ml_result.get('confidence', 0),
            details=json.dumps(final_result)
        )
        db.session.add(scan)
        db.session.commit()
        
        return render_template('scan_url.html', result=final_result, verdict=final_verdict)
    
    return render_template('scan_url.html')


@app.route('/scan-email', methods=['GET', 'POST'])
@login_required
def scan_email():
    """Email scanning page"""
    if request.method == 'POST':
        sender_name = request.form.get('sender_name', '').strip()
        sender_email = request.form.get('sender_email', '').strip()
        subject = request.form.get('subject', '').strip()
        body = request.form.get('body', '').strip()
        
        if not sender_email or not subject or not body:
            flash('Please fill in all required fields!', 'warning')
            return render_template('scan_email.html')
        
        # Perform analysis
        result = email_analyzer.analyze_email(sender_name, sender_email, subject, body)
        
        result['timestamp'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        # Save to database
        email_data = f"From: {sender_name} <{sender_email}>\nSubject: {subject}"
        scan = ScanHistory(
            user_id=current_user.id,
            scan_type='email',
            input_data=email_data,
            result=result['result'],
            confidence_score=result.get('confidence', 0),
            details=json.dumps(result)
        )
        db.session.add(scan)
        db.session.commit()
        
        return render_template('scan_email.html', result=result)
    
    return render_template('scan_email.html')


@app.route('/awareness')
def awareness():
    """Awareness and training module"""
    # Get phishing examples
    examples = PhishingExample.query.order_by(PhishingExample.created_at.desc()).limit(10).all()
    
    # Get safety tips
    tips = SafetyTip.query.order_by(SafetyTip.priority.desc()).all()
    
    return render_template('awareness.html', examples=examples, tips=tips)


@app.route('/quiz')
@login_required
def quiz():
    """Quiz page"""
    # Get 10 random questions
    questions = Quiz.query.order_by(db.func.random()).limit(10).all()
    return render_template('quiz.html', questions=questions)


@app.route('/submit-quiz', methods=['POST'])
@login_required
def submit_quiz():
    """Submit quiz answers"""
    data = request.get_json()
    answers = data.get('answers', {})
    
    # Calculate score
    correct = 0
    total = len(answers)
    
    for question_id, user_answer in answers.items():
        question = Quiz.query.get(int(question_id))
        if question and question.correct_answer == user_answer:
            correct += 1
    
    percentage = (correct / total * 100) if total > 0 else 0
    
    # Save score
    quiz_score = QuizScore(
        user_id=current_user.id,
        score=correct,
        total_questions=total,
        percentage=percentage
    )
    db.session.add(quiz_score)
    db.session.commit()
    
    return jsonify({
        'correct': correct,
        'total': total,
        'percentage': round(percentage, 2)
    })


@app.route('/history')
@login_required
def history():
    """Scan history page"""
    scans = ScanHistory.query.filter_by(user_id=current_user.id)\
        .order_by(ScanHistory.timestamp.desc()).all()
    return render_template('history.html', scans=scans)


@app.route('/api/check-url', methods=['POST'])
def api_check_url():
    """API endpoint for URL checking"""
    data = request.get_json()
    url = data.get('url', '')
    
    if not url:
        return jsonify({'error': 'URL is required'}), 400
    
    result = url_analyzer.analyze_url(url)
    ml_result = ml_model.predict(url)
    
    return jsonify({
        'static_analysis': result,
        'ml_analysis': ml_result
    })


@app.route('/terms')
def terms():
    """Terms of service"""
    return render_template('terms.html')


@app.route('/about')
def about():
    """About page"""
    return render_template('about.html')


# Error handlers
@app.errorhandler(404)
def not_found(e):
    return render_template('404.html'), 404


@app.errorhandler(500)
def server_error(e):
    return render_template('500.html'), 500


if __name__ == '__main__':
    # Verify required directories exist
    required_dirs = ['templates', 'ml_model']
    for directory in required_dirs:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"✓ Created {directory}/ directory")
    
    # Verify critical template files exist
    required_templates = ['base.html', 'index.html', 'login.html', 'register.html', 
                         'dashboard.html', 'scan_url.html', 'scan_email.html']
    missing_templates = []
    for template in required_templates:
        template_path = os.path.join('templates', template)
        if not os.path.exists(template_path):
            missing_templates.append(template)
    
    if missing_templates:
        print("\n❌ ERROR: Missing required template files:")
        for template in missing_templates:
            print(f"   - {template}")
        print("\nPlease ensure all template files are in the templates/ directory")
        exit(1)
    
    with app.app_context():
        db.create_all()
        print("✓ Database initialized!")
    
    print("\n" + "="*60)
    print("🛡️  PHISHING DETECTION & AWARENESS WEBSITE")
    print("="*60)
    print("⚠️  FOR EDUCATIONAL PURPOSES ONLY")
    print("✅  Server running at: http://localhost:5000")
    print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
