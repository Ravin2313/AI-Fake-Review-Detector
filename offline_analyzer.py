"""
Offline AI Analyzer - Rule-Based + Optional HuggingFace Models
Fallback when Gemini fails or quota exceeded
"""
import re

# Try to import transformers (optional)
TRANSFORMERS_AVAILABLE = False
pipeline = None
torch = None

try:
    from transformers import pipeline as _pipeline
    import torch as _torch
    pipeline = _pipeline
    torch = _torch
    TRANSFORMERS_AVAILABLE = True
except Exception as e:
    print(f"⚠️  Transformers not available: {e}")
    print("📋 Using rule-based analysis only (still works!)")

class OfflineAnalyzer:
    """Offline AI analysis using HuggingFace models"""
    
    def __init__(self):
        self.transformers_available = TRANSFORMERS_AVAILABLE
        
        if self.transformers_available:
            self.device = 0 if torch.cuda.is_available() else -1
            print(f"✅ Using device: {'GPU' if self.device == 0 else 'CPU'}")
        else:
            print("📋 Using rule-based analysis (no ML models)")
        
        # Initialize models (lazy loading)
        self._sentiment_analyzer = None
        self._zero_shot_classifier = None
        
    @property
    def sentiment_analyzer(self):
        """Lazy load sentiment analysis model"""
        if not self.transformers_available:
            return None
        if self._sentiment_analyzer is None:
            print("📦 Loading sentiment model...")
            self._sentiment_analyzer = pipeline(
                "sentiment-analysis",
                model="distilbert-base-uncased-finetuned-sst-2-english",
                device=self.device
            )
        return self._sentiment_analyzer
    
    @property
    def zero_shot_classifier(self):
        """Lazy load zero-shot classification model"""
        if not self.transformers_available:
            return None
        if self._zero_shot_classifier is None:
            print("📦 Loading zero-shot classifier...")
            self._zero_shot_classifier = pipeline(
                "zero-shot-classification",
                model="facebook/bart-large-mnli",
                device=self.device
            )
        return self._zero_shot_classifier
    
    def explain_prediction(self, review_text, prediction, confidence):
        """Generate explanation for prediction using rule-based + ML"""
        label = "FAKE" if prediction == 1 else "GENUINE"
        
        # Analyze sentiment (if available)
        sentiment = None
        if self.transformers_available and self.sentiment_analyzer:
            try:
                sentiment = self.sentiment_analyzer(review_text[:512])[0]
            except:
                sentiment = None
        
        # Detect patterns
        patterns = self._detect_patterns(review_text)
        
        # Build explanation
        explanation_parts = []
        
        # Language patterns
        if patterns['excessive_caps']:
            explanation_parts.append("Uses excessive capital letters suggesting promotional intent")
        if patterns['exclamation_count'] > 3:
            explanation_parts.append(f"Contains {patterns['exclamation_count']} exclamation marks indicating exaggerated emotion")
        if patterns['generic_words'] > 2:
            explanation_parts.append("Uses generic promotional phrases without specific details")
        
        # Sentiment analysis (if available)
        if sentiment:
            if sentiment['label'] == 'POSITIVE' and sentiment['score'] > 0.95:
                explanation_parts.append("Extremely positive sentiment may indicate promotional content")
            elif sentiment['label'] == 'NEGATIVE' and sentiment['score'] > 0.95:
                explanation_parts.append("Extremely negative sentiment could be a competitor attack")
        
        # Length analysis
        if patterns['word_count'] < 10:
            explanation_parts.append("Very short review lacks credibility and specific details")
        elif patterns['word_count'] > 100:
            explanation_parts.append("Detailed review with substantial content suggests authenticity")
        
        # Specificity
        if patterns['has_numbers']:
            explanation_parts.append("Contains specific numbers/metrics indicating real experience")
        if patterns['has_time_reference']:
            explanation_parts.append("Mentions time period suggesting actual usage")
        
        # Construct final explanation
        if explanation_parts:
            explanation = f"This review appears {label.lower()} because: " + "; ".join(explanation_parts[:3]) + "."
        else:
            explanation = f"This review is classified as {label} with {confidence:.0%} confidence based on text patterns and sentiment analysis."
        
        return explanation
    
    def detect_ai_generated(self, review_text):
        """Detect if review is AI-generated using zero-shot classification"""
        try:
            # Check patterns first (fast)
            patterns = self._detect_patterns(review_text)
            
            # Rule-based detection
            ai_indicators = 0
            human_indicators = 0
            
            # AI indicators
            if patterns['perfect_grammar'] and patterns['word_count'] > 20:
                ai_indicators += 1
            if patterns['generic_words'] > 2 and not patterns['has_personal_pronouns']:
                ai_indicators += 1
            if not patterns['has_typos'] and patterns['word_count'] > 30:
                ai_indicators += 1
            
            # Human indicators
            if patterns['has_typos'] or patterns['has_informal_language']:
                human_indicators += 1
            if patterns['has_personal_pronouns']:
                human_indicators += 1
            if patterns['has_specific_details']:
                human_indicators += 1
            
            # Zero-shot classification (if available)
            if self.transformers_available and self.zero_shot_classifier and len(review_text) > 20:
                try:
                    result = self.zero_shot_classifier(
                        review_text[:512],
                        candidate_labels=["AI-generated text", "human-written text"],
                        multi_label=False
                    )
                    
                    if result['labels'][0] == "AI-generated text" and result['scores'][0] > 0.6:
                        return f"AI-GENERATED (Confidence: {result['scores'][0]:.0%}). The text shows template-like structure with perfect grammar and generic phrasing typical of AI models."
                    else:
                        return f"HUMAN-WRITTEN (Confidence: {result['scores'][1]:.0%}). The text contains personal touches, informal language, or imperfections typical of human writing."
                except:
                    pass  # Fall through to rule-based
            
            # Fallback to rule-based
            if ai_indicators > human_indicators:
                return "AI-GENERATED. Perfect grammar, generic phrasing, and lack of personal details suggest automated generation."
            else:
                return "HUMAN-WRITTEN. Contains personal pronouns, specific details, or natural imperfections typical of human reviews."
                
        except Exception as e:
            return f"AI Detection unavailable: {str(e)}"
    
    def contextual_plausibility(self, review_text, product_category):
        """Check if review is plausible for product category"""
        if not product_category:
            return "Category not provided for plausibility check"
        
        try:
            # Define category-specific keywords
            category_keywords = {
                'Electronics': ['battery', 'screen', 'performance', 'quality', 'features', 'speed', 'display'],
                'Books': ['story', 'plot', 'characters', 'author', 'pages', 'read', 'chapter'],
                'Home_and_Kitchen': ['quality', 'size', 'material', 'easy', 'clean', 'durable'],
                'Clothing': ['fit', 'size', 'material', 'comfortable', 'color', 'fabric'],
                'Sports': ['quality', 'durable', 'comfortable', 'performance', 'workout'],
                'Toys': ['kids', 'fun', 'play', 'quality', 'age', 'children'],
                'Pet_Supplies': ['pet', 'dog', 'cat', 'quality', 'food', 'animal'],
                'Tools': ['quality', 'durable', 'work', 'easy', 'sturdy', 'build']
            }
            
            # Get relevant keywords
            relevant_keywords = category_keywords.get(product_category, [])
            
            # Check if review mentions category-relevant terms
            review_lower = review_text.lower()
            matches = sum(1 for keyword in relevant_keywords if keyword in review_lower)
            
            # Analyze patterns
            patterns = self._detect_patterns(review_text)
            
            if matches >= 2 and patterns['has_specific_details']:
                return f"PLAUSIBLE. Review mentions {matches} category-relevant features and includes specific details appropriate for {product_category}."
            elif matches >= 1:
                return f"SOMEWHAT PLAUSIBLE. Review mentions some {product_category}-related terms but lacks detailed context."
            else:
                return f"SUSPICIOUS. Review lacks specific details or features relevant to {product_category} category. Generic claims without product-specific information."
                
        except Exception as e:
            return f"Plausibility check unavailable: {str(e)}"
    
    def _detect_patterns(self, text):
        """Detect various text patterns"""
        patterns = {
            'word_count': len(text.split()),
            'exclamation_count': text.count('!'),
            'question_count': text.count('?'),
            'excessive_caps': sum(1 for c in text if c.isupper()) / len(text) > 0.3 if text else False,
            'has_numbers': bool(re.search(r'\d+', text)),
            'has_time_reference': bool(re.search(r'\b(months?|weeks?|days?|years?|hours?)\b', text.lower())),
            'has_personal_pronouns': bool(re.search(r'\b(i|my|me|mine|we|our)\b', text.lower())),
            'has_typos': bool(re.search(r'\b(teh|recieve|occured|seperate)\b', text.lower())),
            'has_informal_language': bool(re.search(r'\b(gonna|wanna|kinda|sorta|yeah|nah)\b', text.lower())),
            'perfect_grammar': not bool(re.search(r'[.!?]\s*[a-z]', text)),  # Simplified check
            'has_specific_details': False,
            'generic_words': 0
        }
        
        # Generic promotional words
        generic_words = ['amazing', 'perfect', 'best', 'great', 'excellent', 'awesome', 'love', 'highly recommend']
        patterns['generic_words'] = sum(1 for word in generic_words if word in text.lower())
        
        # Specific details (numbers, measurements, comparisons)
        if patterns['has_numbers'] or patterns['has_time_reference']:
            patterns['has_specific_details'] = True
        
        return patterns

# Singleton instance
_offline_analyzer = None

def get_offline_analyzer():
    """Get or create offline analyzer instance"""
    global _offline_analyzer
    if _offline_analyzer is None:
        _offline_analyzer = OfflineAnalyzer()
    return _offline_analyzer
