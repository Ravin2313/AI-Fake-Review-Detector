import pandas as pd
import numpy as np
from train_model import FakeReviewDetector
from gemini_analyzer import GeminiAnalyzer
from credibility_scorer import get_credibility_scorer
import config

class ReviewAnalyzer:
    """Complete review analysis system"""
    
    def __init__(self, use_gemini=True):
        self.detector = FakeReviewDetector()
        self.detector.load_model()
        self.use_gemini = use_gemini
        if use_gemini:
            self.gemini = GeminiAnalyzer()
    
    def analyze_review(self, review_text, product_category=None):
        """Complete analysis of a single review"""
        # Prepare data
        df = pd.DataFrame({'text_': [review_text]})
        features = self.detector.prepare_features(df, fit=False)
        
        # ML Prediction
        prediction, probabilities = self.detector.predict(features)
        fake_prob = probabilities[0][1]
        real_prob = probabilities[0][0]
        
        result = {
            'review': review_text,
            'prediction': 'FAKE' if prediction[0] == 1 else 'GENUINE',
            'fake_probability': float(fake_prob),
            'real_probability': float(real_prob),
            'confidence': float(max(fake_prob, real_prob))
        }
        
        # Gemini Analysis (if enabled)
        if self.use_gemini and config.GEMINI_API_KEY != 'your-api-key-here':
            try:
                result['explanation'] = self.gemini.explain_prediction(
                    review_text, prediction[0], result['confidence']
                )
                result['ai_detection'] = self.gemini.detect_ai_generated(review_text)
                
                if product_category:
                    result['plausibility'] = self.gemini.contextual_plausibility(
                        review_text, product_category
                    )
            except Exception as e:
                result['gemini_error'] = str(e)
        
        # Apply post-processing rules to improve accuracy
        from improved_predictor import apply_post_processing_rules
        result = apply_post_processing_rules(result, review_text)
        
        # Calculate Credibility Score
        scorer = get_credibility_scorer()
        credibility = scorer.calculate_score(result, review_text)
        result['credibility_score'] = credibility
        
        return result
    
    def analyze_batch(self, reviews_df):
        """Analyze multiple reviews"""
        results = []
        for idx, row in reviews_df.iterrows():
            result = self.analyze_review(
                row['text_'],
                row.get('category', None)
            )
            results.append(result)
        return pd.DataFrame(results)

def main():
    """Demo prediction"""
    print("=" * 60)
    print("FAKE REVIEW DETECTION - PREDICTION DEMO")
    print("=" * 60)
    
    # Initialize analyzer
    analyzer = ReviewAnalyzer(use_gemini=False)  # Set True if you have Gemini API key
    
    # Test reviews
    test_reviews = [
        "This product is absolutely amazing! Best purchase ever! Love it so much! Perfect!",
        "I bought this for my daughter's birthday. The quality is decent for the price. Shipping took 5 days. The color is slightly different from the picture but overall satisfied.",
        "Great product! Highly recommend! Five stars! Amazing quality!",
        "After using this for 3 months, I noticed the battery life decreased. Customer service was helpful though. Would give 3.5 stars if possible."
    ]
    
    print("\nAnalyzing test reviews...\n")
    
    for i, review in enumerate(test_reviews, 1):
        print(f"Review {i}:")
        print(f"Text: {review[:80]}...")
        
        result = analyzer.analyze_review(review)
        
        print(f"Prediction: {result['prediction']}")
        print(f"Confidence: {result['confidence']:.2%}")
        print(f"Fake Probability: {result['fake_probability']:.2%}")
        print(f"Real Probability: {result['real_probability']:.2%}")
        print("-" * 60)
        print()

if __name__ == "__main__":
    main()
