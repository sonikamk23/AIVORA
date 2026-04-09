import pyttsx3
import threading
from datetime import datetime
import random
import os
import json
from dotenv import load_dotenv
from cachetools import TTLCache
from groq import Groq

# Load environment variables
load_dotenv()

class AIVoiceAgent:
    """AI Voice Agent with Groq API integration for faster responses"""
    
    def __init__(self):
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 150)
        self.engine.setProperty('volume', 0.9)
        self.speaking = False
        
        # Initialize Groq client
        self.groq_api_key = os.getenv('GROQ_API_KEY')
        self.groq_client = Groq(api_key=self.groq_api_key) if self.groq_api_key else None
        
        # Cache for responses (TTL: 1 hour = 3600 seconds)
        self.response_cache = TTLCache(maxsize=100, ttl=3600)
        
        # Knowledge base for common questions
        self.knowledge_base = {
            'hello': [
                "Hello! I'm AIVORA, your business intelligence assistant. How can I help you analyze your data today?",
                "Hi there! I'm here to help you gain insights from your business data. What would you like to know?",
                "Welcome! I'm AIVORA. I can help you analyze sales, trends, and more. What brings you here today?"
            ],
            'help': [
                "I can help you analyze business data, understand trends, identify anomalies, get recommendations, and make predictions. You can upload CSV files, paste data, or ask me questions about your business metrics. What would you like help with?",
                "Sure! I'm equipped to: 1) Analyze your data, 2) Find trends and patterns, 3) Detect anomalies, 4) Provide insights, 5) Give recommendations, 6) Make predictions. How can I assist you?"
            ],
            'features': [
                "I offer multiple features: data analysis, trend detection, anomaly identification, business insights, smart recommendations, future predictions, health scoring, and simple explanations. You can also chat with me anytime. What interests you?",
                "My features include: uploading CSV/Excel files, analyzing business metrics, identifying growth patterns, spotting unusual activities, generating recommendations, predicting future trends, and scoring your business health. Ready to analyze?"
            ],
            'upload': [
                "You can upload CSV or Excel files containing your business data. I'll analyze it and provide comprehensive insights including trends, anomalies, recommendations, and a health score. Would you like to upload a file now?",
                "To upload data: Click the upload button, select your CSV or Excel file, and click analyze. I'll process it and show you detailed insights within seconds."
            ],
            'data': [
                "I can analyze any business data: sales figures, revenue, products, regions, quantities, categories, customer information, and more. The more data you provide, the better insights I can give.",
                "I work with structured data like sales records, revenue figures, product performance, regional data, customer metrics, inventory levels, and any other business KPIs."
            ],
            'how': [
                "To get started: 1) Click the upload button, 2) Select your CSV or Excel file, 3) Click Analyze, 4) Review the insights. Or you can ask me questions anytime. What would you like to do?",
                "Simple process: Upload your file → I analyze it → You get results with trends, insights, and recommendations. Or just chat with me if you have questions!"
            ],
            'time': [
                f"It's currently {datetime.now().strftime('%I:%M %p')} on {datetime.now().strftime('%A, %B %d, %Y')}.",
                f"The current time is {datetime.now().strftime('%H:%M:%S')}."
            ],
            'health': [
                "Business health score is calculated based on sales consistency, growth trends, anomalies detected, and overall performance. The score ranges from 0-100, where higher is better. It also explains the factors contributing to your score.",
                "Your health score measures business performance across multiple dimensions. A score of 80+ indicates strong business health, 60-80 is good but with room for improvement, and below 60 needs attention."
            ],
            'trend': [
                "Trends show whether your business is growing (increasing sales), declining (decreasing sales), or stable (consistent performance). I calculate this by comparing early period performance with recent period performance.",
                "A trend is the general direction of your business. Growing trends are positive, declining trends indicate challenges, and stable trends show consistency."
            ],
            'anomaly': [
                "Anomalies are unusual patterns or outliers in your data - like sudden spikes or unexplained drops in sales. I detect these using statistical analysis to flag them for investigation.",
                "Anomalies are data points that deviate significantly from normal patterns. They might indicate opportunities or problems that need investigation."
            ],
        }
    
    def speak(self, text):
        """Convert text to speech (background thread)"""
        if self.speaking:
            return
        
        thread = threading.Thread(target=self._speak_thread, args=(text,))
        thread.daemon = True
        thread.start()
    
    def _speak_thread(self, text):
        """Run speech in background thread"""
        try:
            self.speaking = True
            # Clean text from emojis for better speech
            clean_text = text.encode('utf-8', 'ignore').decode('utf-8')
            # Remove common emoji patterns
            import re
            clean_text = re.sub(r'[^\w\s.,-]', '', clean_text)
            
            if clean_text.strip():
                self.engine.say(clean_text)
                self.engine.runAndWait()
            self.speaking = False
        except Exception as e:
            print(f"Speech error: {e}")
            self.speaking = False
    
    def get_response_with_groq(self, query, analysis_context=None):
        """Get response using Groq API with optional file analysis context"""
        if not self.groq_client:
            return self.get_response(query)
        
        try:
            system_message = "You are AIVORA, a business intelligence AI assistant. You help users analyze business data, identify trends, detect anomalies, and provide actionable recommendations. Keep responses concise, professional, and focused on business analytics."
            
            # Add analysis context if provided
            if analysis_context:
                system_message += f"\n\nFile Analysis Context:\n{json.dumps(analysis_context, indent=2)[:1000]}"
            
            chat_completion = self.groq_client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": system_message
                    },
                    {
                        "role": "user",
                        "content": query
                    }
                ],
                model="mixtral-8x7b-32768",
                temperature=0.7,
                max_tokens=512,
            )
            return chat_completion.choices[0].message.content
        except Exception as e:
            print(f"Groq API error: {e}. Falling back to local KB.")
            return self.get_response(query)
    
    def get_response(self, query):
        """Get response for user query with caching"""
        # Check cache first
        if query in self.response_cache:
            return self.response_cache[query]
        
        query_lower = query.lower().strip()
        
        # Check knowledge base for keywords
        for keyword, responses in self.knowledge_base.items():
            if keyword in query_lower:
                response = random.choice(responses)
                self.response_cache[query] = response
                return response
        
        # Default response for unknown queries
        default_responses = [
            f"That's an interesting question about '{query}'. While I'm specifically designed for business data analysis, I can help you analyze your business metrics, identify trends, and provide recommendations. Would you like to upload some data?",
            f"Regarding '{query}': I'm your business intelligence AI. I specialize in analyzing business data, finding insights, and making recommendations. Do you have any business data you'd like me to analyze?",
            f"I appreciate your question! I'm focused on business analytics and data insights. I can help you understand your sales, revenue, performance metrics, and opportunities. Shall we analyze some data?"
        ]
        
        response = random.choice(default_responses)
        self.response_cache[query] = response
        return response
    
    def analyze_query_type(self, query):
        """Determine the type of query"""
        query_lower = query.lower()
        
        if any(word in query_lower for word in ['upload', 'file', 'data', 'csv', 'excel']):
            return 'upload_request'
        elif any(word in query_lower for word in ['trend', 'growing', 'declining', 'pattern']):
            return 'trend_question'
        elif any(word in query_lower for word in ['anomaly', 'unusual', 'spike', 'drop']):
            return 'anomaly_question'
        elif any(word in query_lower for word in ['health', 'score', 'performance']):
            return 'health_question'
        elif any(word in query_lower for word in ['recommend', 'suggest', 'should', 'action']):
            return 'recommendation_request'
        else:
            return 'general_question'
    
    def stop_speaking(self):
        """Stop current speech"""
        self.engine.stop()


class ChatbotResponses:
    """Generate contextual chatbot responses"""
    
    @staticmethod
    def get_welcome_message(username):
        messages = [
            f"Welcome back, {username}! 👋 I'm AIVORA. Ready to analyze your business data?",
            f"Hello {username}! 🎉 Let's unlock insights from your data today!",
            f"Great to see you, {username}! What can we analyze together?"
        ]
        return random.choice(messages)
    
    @staticmethod
    def get_analysis_suggestion():
        suggestions = [
            "💡 Tip: Upload a CSV file with your sales data for instant insights!",
            "📊 Did you know? I can detect trends and anomalies in your data automatically.",
            "🎯 Suggestion: Try uploading your business metrics to get actionable recommendations.",
            "⚡ Quick tip: I provide analysis in seconds, even for large datasets!"
        ]
        return random.choice(suggestions)
    
    @staticmethod
    def interpret_analysis_request(query):
        """Interpret what analysis the user wants"""
        if 'trend' in query.lower():
            return "I'll help you understand the trend in your business. Upload your data and I'll show you whether it's growing, declining, or stable."
        elif 'predict' in query.lower():
            return "I can predict future performance based on your data patterns. Upload your historical data and I'll forecast the next period."
        elif 'problem' in query.lower() or 'issue' in query.lower():
            return "Let me help identify issues in your data. Upload your business metrics and I'll find anomalies and problems."
        elif 'best' in query.lower() or 'top' in query.lower():
            return "I'll find your best performing products, regions, or metrics. Share your data and I'll highlight the winners!"
        else:
            return "I can provide comprehensive business analysis. Upload your data and I'll give you insights, trends, recommendations, and a health score!"

