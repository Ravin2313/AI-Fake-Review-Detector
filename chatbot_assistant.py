"""
AI Chatbot Assistant - Interactive help for fake review detection
"""
import google.generativeai as genai
import config

class ChatbotAssistant:
    """AI-powered chatbot for review analysis assistance"""
    
    def __init__(self):
        self.conversation_history = []
        self.gemini_available = False
        
        try:
            if config.GEMINI_API_KEY and config.GEMINI_API_KEY != 'your-api-key-here':
                genai.configure(api_key=config.GEMINI_API_KEY)
                self.model = genai.GenerativeModel('gemini-2.0-flash-exp')
                self.gemini_available = True
                print("✅ Chatbot initialized with Gemini AI")
            else:
                print("⚠️  Chatbot running in rule-based mode")
        except Exception as e:
            print(f"⚠️  Chatbot initialization failed: {e}")
    
    def chat(self, user_message, context=None):
        """
        Process user message and return AI response
        
        Args:
            user_message: User's question/message
            context: Optional context (recent analysis results)
        """
        # Add to conversation history
        self.conversation_history.append({
            'role': 'user',
            'message': user_message
        })
        
        # Generate response
        if self.gemini_available:
            response = self._gemini_response(user_message, context)
        else:
            response = self._rule_based_response(user_message, context)
        
        # Add to history
        self.conversation_history.append({
            'role': 'assistant',
            'message': response
        })
        
        return response
    
    def _gemini_response(self, user_message, context):
        """Generate response using Gemini AI"""
        try:
            # Build context-aware prompt
            system_prompt = """You are an AI assistant specialized in fake review detection. 
You help users understand:
- How to identify fake reviews
- What makes reviews credible
- How the AI detection system works
- Tips for spotting suspicious patterns

Be helpful, concise, and educational. Use emojis occasionally for friendliness.
Keep responses under 150 words unless asked for detailed explanation."""

            # Add context if available
            if context:
                context_info = f"\n\nRecent Analysis Context:\n{context}"
            else:
                context_info = ""
            
            full_prompt = f"{system_prompt}\n\nUser Question: {user_message}{context_info}"
            
            response = self.model.generate_content(full_prompt)
            return response.text
            
        except Exception as e:
            return self._rule_based_response(user_message, context)
    
    def _rule_based_response(self, user_message, context):
        """Fallback rule-based responses"""
        message_lower = user_message.lower()
        
        # Greeting
        if any(word in message_lower for word in ['hi', 'hello', 'hey']):
            return "👋 Hello! I'm your AI assistant for fake review detection. Ask me anything about spotting fake reviews, understanding credibility scores, or how our system works!"
        
        # How to spot fake reviews
        if 'spot' in message_lower or 'identify' in message_lower or 'detect' in message_lower:
            return """🔍 Here's how to spot fake reviews:

1. **Too Generic** - "Amazing! Perfect! Love it!" without specifics
2. **No Details** - Lacks product features, usage experience
3. **Extreme Language** - Excessive exclamations, all caps
4. **Too Short** - Less than 15 words with generic praise
5. **Repetitive** - Same phrases across multiple reviews
6. **Contradictory** - Text doesn't match rating

Our AI checks all these patterns automatically! 🤖"""
        
        # Credibility score
        if 'credibility' in message_lower or 'score' in message_lower:
            return """📊 Credibility Score (0-100) combines:

• **ML Confidence** (40 pts) - Machine learning prediction
• **AI Authenticity** (25 pts) - Human vs AI-written
• **Plausibility** (15 pts) - Claims match category
• **Review Quality** (20 pts) - Detail richness

**Ratings:**
⭐⭐⭐⭐⭐ 85-100: Highly Credible
⭐⭐⭐⭐ 70-84: Credible
⭐⭐⭐ 55-69: Moderate
⭐⭐ 40-54: Questionable
⭐ 0-39: Not Credible"""
        
        # Real reviews
        if 'real' in message_lower or 'genuine' in message_lower or 'authentic' in message_lower:
            return """✅ Real reviews typically have:

• **Specific Details** - "Battery lasts 6-7 hours"
• **Timeline** - "Used for 3 months"
• **Balanced Opinion** - Pros AND cons
• **Personal Context** - "I bought this for my office"
• **Product Names** - Mentions specific features
• **Realistic Tone** - Not overly promotional

Example: "I bought this laptop 3 months ago. Battery is decent (6-7 hours) but speakers could be better." ✨"""
        
        # How system works
        if 'how' in message_lower and ('work' in message_lower or 'system' in message_lower):
            return """🤖 Our system uses:

1. **XGBoost ML Model** - Trained on 40,000+ reviews
2. **Feature Engineering** - 12 text patterns analyzed
3. **Gemini AI** - Explains WHY review is fake/real
4. **Smart Rules** - Catches obvious patterns
5. **Credibility Scoring** - Combines all signals

**Accuracy:** 85-90% on test data
**Speed:** <200ms per review

It's like having an expert reviewer analyzing every review! 🎯"""
        
        # Help
        if 'help' in message_lower or 'what can you' in message_lower:
            return """💡 I can help you with:

• Understanding credibility scores
• Learning to spot fake reviews
• Explaining analysis results
• Tips for genuine reviews
• How our AI system works
• Best practices for review analysis

Just ask me anything! For example:
"How do I spot fake reviews?"
"What makes a review credible?"
"Explain the credibility score" """
        
        # Default response
        return """I'm here to help with fake review detection! 🤖

Try asking:
• "How do I spot fake reviews?"
• "What is credibility score?"
• "What makes reviews genuine?"
• "How does the system work?"

Or just chat with me about any review-related questions!"""
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []
    
    def get_history(self):
        """Get conversation history"""
        return self.conversation_history

# Singleton instance
_chatbot = None

def get_chatbot():
    """Get or create chatbot instance"""
    global _chatbot
    if _chatbot is None:
        _chatbot = ChatbotAssistant()
    return _chatbot
