from flask import Flask, render_template, request, jsonify, redirect, url_for, session, flash
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.utils import secure_filename
from datetime import datetime
import os
import traceback
import json
from dotenv import load_dotenv
from cachetools import TTLCache

from models import db, User, AnalysisHistory, ChatMessage
from business_agent import BusinessAnalystAgent
from ai_agent import AIVoiceAgent, ChatbotResponses
import pandas as pd

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'aivora-secret-key-2024-secure')
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///aivora_users.db')
app.config['SQLALCHEMY_ECHO'] = False
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {
    'pool_size': 10,
    'pool_recycle': 3600,
    'pool_pre_ping': True,
    'connect_args': {'timeout': 15}
}
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = int(os.getenv('MAX_CONTENT_LENGTH', 16 * 1024 * 1024))

# Initialize extensions
db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Create uploads folder
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize AI Agent with Groq support
ai_agent = AIVoiceAgent()

# Analysis cache (TTL: 30 minutes = 1800 seconds)
analysis_cache = TTLCache(maxsize=50, ttl=1800)

ALLOWED_EXTENSIONS = {'csv', 'xlsx', 'xls'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# ==================== AUTHENTICATION ROUTES ====================

@app.route('/')
def index():
    """Landing page"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return render_template('landing.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        full_name = data.get('full_name')
        
        if not username or not email or not password:
            return jsonify({'error': 'Missing required fields'}), 400
        
        if User.query.filter_by(username=username).first():
            return jsonify({'error': 'Username already exists'}), 400
        
        if User.query.filter_by(email=email).first():
            return jsonify({'error': 'Email already registered'}), 400
        
        user = User(username=username, email=email, full_name=full_name)
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        login_user(user)
        return jsonify({'success': True, 'redirect': url_for('dashboard')})
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            user.last_login = datetime.utcnow()
            db.session.commit()
            login_user(user)
            return jsonify({'success': True, 'redirect': url_for('dashboard')})
        
        return jsonify({'error': 'Invalid username or password'}), 401
    
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    """User logout"""
    logout_user()
    return redirect(url_for('index'))

# ==================== DASHBOARD ROUTES ====================

@app.route('/dashboard')
@login_required
def dashboard():
    """Main dashboard"""
    return render_template('dashboard.html', user=current_user)

@app.route('/profile')
@login_required
def profile():
    """User profile page"""
    return render_template('profile.html', user=current_user)

@app.route('/api/profile', methods=['GET', 'POST'])
@login_required
def api_profile():
    """Get or update user profile"""
    if request.method == 'GET':
        return jsonify(current_user.get_full_profile())
    
    data = request.get_json()
    
    if 'full_name' in data:
        current_user.full_name = data['full_name']
    if 'company' in data:
        current_user.company = data['company']
    if 'industry' in data:
        current_user.industry = data['industry']
    if 'preferences' in data:
        current_user.update_preferences(**data['preferences'])
    
    db.session.commit()
    return jsonify({'success': True, 'profile': current_user.get_full_profile()})

# ==================== ANALYSIS ROUTES ====================

@app.route('/analyze', methods=['POST'])
@login_required
def analyze():
    """Analyze business data with caching optimization"""
    try:
        if 'file' in request.files:
            file = request.files['file']
            
            if file.filename == '':
                return jsonify({'error': 'No file selected'}), 400
            
            if not allowed_file(file.filename):
                return jsonify({'error': 'File type not allowed. Use CSV or Excel files.'}), 400
            
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            if filename.endswith('.csv'):
                df = pd.read_csv(filepath)
            else:
                df = pd.read_excel(filepath)
        
        elif 'json_data' in request.form:
            import io
            json_str = request.form['json_data']
            df = pd.read_json(io.StringIO(json_str))
        
        else:
            return jsonify({'error': 'No data provided'}), 400
        
        # Create cache key from data hash
        import hashlib
        data_hash = hashlib.md5(pd.util.hash_pandas_object(df, index=True).values).hexdigest()
        cache_key = f"{current_user.id}_{data_hash}"
        
        # Check cache first
        if cache_key in analysis_cache:
            results = analysis_cache[cache_key]
        else:
            # Analyze data
            agent = BusinessAnalystAgent(df)
            results = agent.analyze()
            analysis_cache[cache_key] = results
        
        # Save to history (always save for record keeping)
        history = AnalysisHistory(
            user_id=current_user.id,
            file_name=request.files.get('file').filename if 'file' in request.files else 'json_upload',
            results=results
        )
        current_user.analyses_count += 1
        db.session.add(history)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'analysis': results
        }), 200
    
    except Exception as e:
        error_trace = traceback.format_exc()
        print(error_trace)
        return jsonify({
            'error': str(e),
            'trace': error_trace
        }), 500

@app.route('/api/history')
@login_required
def get_history():
    """Get user analysis history"""
    histories = AnalysisHistory.query.filter_by(user_id=current_user.id).order_by(
        AnalysisHistory.created_at.desc()
    ).limit(10).all()
    
    return jsonify([{
        'id': h.id,
        'file_name': h.file_name,
        'created_at': h.created_at.strftime('%Y-%m-%d %H:%M'),
        'health_score': h.results.get('health_score', {}).get('score', 'N/A') if h.results else 'N/A'
    } for h in histories])

# ==================== AI AGENT ROUTES ====================

@app.route('/chat', methods=['POST'])
@login_required
def chat():
    """Chat with AI agent with file upload support"""
    try:
        message = request.form.get('message', '')
        enable_voice = request.form.get('enable_voice', 'false').lower() == 'true'
        
        # Handle file upload
        uploaded_file = None
        if 'file' in request.files:
            file = request.files['file']
            if file.filename != '':
                if not allowed_file(file.filename):
                    return jsonify({'error': 'File type not allowed. Use CSV or Excel files.'}), 400
                
                filename = secure_filename(file.filename)
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                uploaded_file = filepath
                
                # Load and analyze the file
                if filename.endswith('.csv'):
                    df = pd.read_csv(filepath)
                else:
                    df = pd.read_excel(filepath)
                
                # Create agent and analyze
                agent = BusinessAnalystAgent(df)
                analysis = agent.analyze()
                
                # Store analysis in session for context
                session['current_analysis'] = analysis
                session['current_file'] = filename
                
                # Generate response about the file
                message = f"I've analyzed your file '{filename}' with {len(df)} records. {message}".strip()
        
        if not message and not uploaded_file:
            return jsonify({'error': 'No message or file provided'}), 400
        
        # Get AI response with context
        response = ai_agent.get_response_with_groq(message)
        query_type = ai_agent.analyze_query_type(message)
        
        # Save to chat history
        chat_msg = ChatMessage(
            user_id=current_user.id,
            message=message,
            response=response,
            message_type=query_type
        )
        db.session.add(chat_msg)
        db.session.commit()
        
        # Speak if enabled
        if enable_voice and current_user.preferences.get('voice_enabled', True):
            ai_agent.speak(response)
        
        return jsonify({
            'success': True,
            'response': response,
            'message_type': query_type
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/chat-history')
@login_required
def chat_history():
    """Get user chat history"""
    messages = ChatMessage.query.filter_by(user_id=current_user.id).order_by(
        ChatMessage.created_at.desc()
    ).limit(20).all()
    
    return jsonify([{
        'message': m.message,
        'response': m.response,
        'type': m.message_type,
        'created_at': m.created_at.strftime('%H:%M:%S')
    } for m in reversed(messages)])

@app.route('/sample-data', methods=['GET'])
def get_sample_data():
    """Return sample data for demonstration"""
    sample_data = {
        'date': ['2024-01-01', '2024-01-02', '2024-01-03', '2024-01-04', '2024-01-05',
                 '2024-01-06', '2024-01-07', '2024-01-08', '2024-01-09', '2024-01-10'],
        'product': ['Product A', 'Product B', 'Product A', 'Product C', 'Product B',
                    'Product A', 'Product C', 'Product B', 'Product A', 'Product C'],
        'region': ['North', 'South', 'East', 'West', 'North',
                   'South', 'East', 'West', 'North', 'South'],
        'sales': [5000, 3500, 6200, 4100, 5800, 7200, 3900, 4500, 6800, 4200]
    }
    return jsonify(sample_data)

@app.route('/api/user-stats')
@login_required
def user_stats():
    """Get user statistics"""
    analyses_count = AnalysisHistory.query.filter_by(user_id=current_user.id).count()
    messages_count = ChatMessage.query.filter_by(user_id=current_user.id).count()
    
    return jsonify({
        'analyses_by_user': analyses_count,
        'messages_with_ai': messages_count,
        'member_since': current_user.created_at.strftime('%B %d, %Y'),
        'account_age_days': (datetime.utcnow() - current_user.created_at).days
    })

# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Page not found'}), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Server error'}), 500

# ==================== DATABASE INITIALIZATION ====================

def init_db():
    """Initialize database"""
    with app.app_context():
        db.create_all()
        print("[OK] Database tables created!")

if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5000, host='localhost')
