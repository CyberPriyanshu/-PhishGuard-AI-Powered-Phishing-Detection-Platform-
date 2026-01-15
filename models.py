from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

db = SQLAlchemy()

class User(UserMixin, db.Model):
    """User model for authentication"""
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    scans = db.relationship('ScanHistory', backref='user', lazy=True)
    quiz_scores = db.relationship('QuizScore', backref='user', lazy=True)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def __repr__(self):
        return f'<User {self.username}>'


class ScanHistory(db.Model):
    """Store scan history for URLs and emails"""
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    scan_type = db.Column(db.String(20), nullable=False)  # 'url' or 'email'
    input_data = db.Column(db.Text, nullable=False)
    result = db.Column(db.String(20), nullable=False)  # 'safe', 'suspicious', 'phishing'
    confidence_score = db.Column(db.Float)
    details = db.Column(db.Text)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Scan {self.scan_type} - {self.result}>'


class PhishingExample(db.Model):
    """Store phishing examples for awareness module"""
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    category = db.Column(db.String(50), nullable=False)  # 'email', 'url', 'sms'
    example_text = db.Column(db.Text, nullable=False)
    explanation = db.Column(db.Text, nullable=False)
    warning_signs = db.Column(db.Text)  # JSON format
    is_phishing = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<PhishingExample {self.title}>'


class Quiz(db.Model):
    """Quiz questions for awareness training"""
    id = db.Column(db.Integer, primary_key=True)
    question = db.Column(db.Text, nullable=False)
    option_a = db.Column(db.String(200), nullable=False)
    option_b = db.Column(db.String(200), nullable=False)
    option_c = db.Column(db.String(200), nullable=False)
    option_d = db.Column(db.String(200), nullable=False)
    correct_answer = db.Column(db.String(1), nullable=False)  # 'A', 'B', 'C', 'D'
    explanation = db.Column(db.Text)
    difficulty = db.Column(db.String(20), default='medium')  # 'easy', 'medium', 'hard'
    category = db.Column(db.String(50))
    
    def __repr__(self):
        return f'<Quiz Question {self.id}>'


class QuizScore(db.Model):
    """Store user quiz scores"""
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    score = db.Column(db.Integer, nullable=False)
    total_questions = db.Column(db.Integer, nullable=False)
    percentage = db.Column(db.Float)
    time_taken = db.Column(db.Integer)  # seconds
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<QuizScore {self.score}/{self.total_questions}>'


class SafetyTip(db.Model):
    """Safety tips and best practices"""
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(50))  # 'email', 'browsing', 'passwords', etc.
    icon = db.Column(db.String(50))
    priority = db.Column(db.Integer, default=0)
    
    def __repr__(self):
        return f'<SafetyTip {self.title}>'
