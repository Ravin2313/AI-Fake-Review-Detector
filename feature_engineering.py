import re
import pandas as pd
import numpy as np
from textblob import TextBlob
import nltk
from nltk.corpus import stopwords

# Download required NLTK data
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

class FeatureExtractor:
    """Extract advanced features from review text"""
    
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
    
    def extract_features(self, text):
        """Extract multiple features from review text"""
        features = {}
        
        # Basic text features
        features['length'] = len(text)
        features['word_count'] = len(text.split())
        features['avg_word_length'] = np.mean([len(word) for word in text.split()]) if text.split() else 0
        
        # Character-based features
        features['capital_ratio'] = sum(1 for c in text if c.isupper()) / len(text) if len(text) > 0 else 0
        features['exclamation_count'] = text.count('!')
        features['question_count'] = text.count('?')
        features['dot_count'] = text.count('.')
        
        # Sentiment analysis
        blob = TextBlob(text)
        features['polarity'] = blob.sentiment.polarity
        features['subjectivity'] = blob.sentiment.subjectivity
        
        # Promotional language indicators
        promo_words = ['love', 'great', 'perfect', 'amazing', 'excellent', 'best', 'awesome']
        features['promo_word_count'] = sum(1 for word in text.lower().split() if word in promo_words)
        
        # Repetition detection
        words = text.lower().split()
        features['unique_word_ratio'] = len(set(words)) / len(words) if len(words) > 0 else 0
        
        # Extreme sentiment indicators
        features['has_extreme_positive'] = 1 if any(word in text.lower() for word in ['love', 'perfect', 'amazing']) else 0
        features['has_extreme_negative'] = 1 if any(word in text.lower() for word in ['terrible', 'worst', 'horrible']) else 0
        
        return features
    
    def extract_batch(self, texts):
        """Extract features for multiple texts"""
        return pd.DataFrame([self.extract_features(text) for text in texts])
