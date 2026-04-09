from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

db = SQLAlchemy()

class User(UserMixin, db.Model):
    """User model for authentication and profile management"""
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    full_name = db.Column(db.String(120))
    company = db.Column(db.String(120))
    industry = db.Column(db.String(50))
    profile_pic = db.Column(db.String(255), default='default.jpg')
    preferences = db.Column(db.JSON, default=lambda: {
        'voice_enabled': True,
        'theme': 'dark',
        'notifications': True
    })
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_login = db.Column(db.DateTime)
    analyses_count = db.Column(db.Integer, default=0)
    
    def set_password(self, password):
        """Hash and set password"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Check if provided password matches hash"""
        return check_password_hash(self.password_hash, password)
    
    def update_preferences(self, **kwargs):
        """Update user preferences"""
        if not self.preferences:
            self.preferences = {}
        self.preferences.update(kwargs)
        db.session.commit()
    
    def get_full_profile(self):
        """Get complete user profile"""
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'full_name': self.full_name,
            'company': self.company,
            'industry': self.industry,
            'profile_pic': self.profile_pic,
            'preferences': self.preferences,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S'),
            'last_login': self.last_login.strftime('%Y-%m-%d %H:%M:%S') if self.last_login else 'Never',
            'analyses_count': self.analyses_count
        }
    
    def __repr__(self):
        return f'<User {self.username}>'

class AnalysisHistory(db.Model):
    """Store user analysis history"""
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False, index=True)
    file_name = db.Column(db.String(255))
    analysis_type = db.Column(db.String(50), default='business')
    results = db.Column(db.JSON)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    
    user = db.relationship('User', backref=db.backref('analyses', lazy=True))
    
    __table_args__ = (db.Index('idx_user_created', 'user_id', 'created_at'),)
    
    def __repr__(self):
        return f'<Analysis {self.id} by User {self.user_id}>'

class ChatMessage(db.Model):
    """Store chat history with AI agent"""
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False, index=True)
    message = db.Column(db.Text, nullable=False)
    response = db.Column(db.Text, nullable=False)
    message_type = db.Column(db.String(50), default='query', index=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    
    user = db.relationship('User', backref=db.backref('messages', lazy=True))
    
    __table_args__ = (db.Index('idx_chat_user_created', 'user_id', 'created_at'),)
    
    def __repr__(self):
        return f'<Message {self.id} from User {self.user_id}>'
