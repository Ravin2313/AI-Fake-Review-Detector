import google.generativeai as genai
import config
from offline_analyzer import get_offline_analyzer

class GeminiAnalyzer:
    """Gemini AI for explainability and advanced analysis with offline fallback"""
    
    def __init__(self):
        self.gemini_available = False
        self.offline_analyzer = None
        
        try:
            if config.GEMINI_API_KEY and config.GEMINI_API_KEY != 'your-api-key-here':
                genai.configure(api_key=config.GEMINI_API_KEY)
                self.model = genai.GenerativeModel('gemini-2.5-flash')
                self.gemini_available = True
                print("✅ Gemini AI initialized")
            else:
                print("⚠️  Gemini API key not configured, using offline models")
                self.offline_analyzer = get_offline_analyzer()
        except Exception as e:
            print(f"⚠️  Gemini initialization failed: {e}")
            print("📦 Falling back to offline HuggingFace models")
            self.offline_analyzer = get_offline_analyzer()
    
    def explain_prediction(self, review_text, prediction, confidence):
        """Generate explanation for why review is fake/real"""
        # Try Gemini first
        if self.gemini_available:
            try:
                label = "FAKE" if prediction == 1 else "GENUINE"
                prompt = f"""Analyze this product review and explain why it appears to be {label}.

Review: "{review_text}"

Prediction: {label}
Confidence: {confidence:.2%}

Provide a concise explanation covering:
1. Language patterns (promotional, generic, specific details)
2. Emotional tone (excessive, balanced, authentic)
3. Credibility indicators (personal experience, product details)
4. Red flags or trust signals

Keep response under 100 words."""
                
                response = self.model.generate_content(prompt)
                return response.text
            except Exception as e:
                print(f"⚠️  Gemini failed: {e}, using offline fallback")
                if self.offline_analyzer is None:
                    self.offline_analyzer = get_offline_analyzer()
        
        # Fallback to offline analyzer
        if self.offline_analyzer is None:
            self.offline_analyzer = get_offline_analyzer()
        return self.offline_analyzer.explain_prediction(review_text, prediction, confidence)
    
    def detect_ai_generated(self, review_text):
        """Detect if review is AI-generated"""
        # Try Gemini first
        if self.gemini_available:
            try:
                prompt = f"""Analyze if this review was written by AI or a human.

Review: "{review_text}"

Look for:
- Overly perfect grammar/structure
- Generic phrasing
- Lack of personal details
- Template-like patterns

Respond with: "AI-GENERATED" or "HUMAN-WRITTEN" followed by brief reasoning (max 50 words)."""
                
                response = self.model.generate_content(prompt)
                return response.text
            except Exception as e:
                print(f"⚠️  Gemini failed: {e}, using offline fallback")
                if self.offline_analyzer is None:
                    self.offline_analyzer = get_offline_analyzer()
        
        # Fallback to offline analyzer
        if self.offline_analyzer is None:
            self.offline_analyzer = get_offline_analyzer()
        return self.offline_analyzer.detect_ai_generated(review_text)
    
    def contextual_plausibility(self, review_text, product_category):
        """Check if review claims are plausible for product category"""
        # Try Gemini first
        if self.gemini_available:
            try:
                prompt = f"""Check if this review makes sense for the product category.

Category: {product_category}
Review: "{review_text}"

Are the claims realistic and relevant? Look for:
- Category-appropriate features mentioned
- Logical use cases
- Realistic expectations

Respond with: "PLAUSIBLE" or "SUSPICIOUS" with brief reason (max 40 words)."""
                
                response = self.model.generate_content(prompt)
                return response.text
            except Exception as e:
                print(f"⚠️  Gemini failed: {e}, using offline fallback")
                if self.offline_analyzer is None:
                    self.offline_analyzer = get_offline_analyzer()
        
        # Fallback to offline analyzer
        if self.offline_analyzer is None:
            self.offline_analyzer = get_offline_analyzer()
        return self.offline_analyzer.contextual_plausibility(review_text, product_category)
