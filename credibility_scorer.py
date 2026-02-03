"""
Review Credibility Scorer - Combines all signals into single 0-100 score
"""
import re

class CredibilityScorer:
    """Calculate comprehensive credibility score for reviews"""
    
    def __init__(self):
        pass
    
    def calculate_score(self, result, review_text):
        """
        Calculate credibility score (0-100) based on multiple factors
        
        Higher score = More credible/trustworthy review
        Lower score = Less credible/suspicious review
        """
        score = 0
        breakdown = {}
        
        # 1. ML Model Confidence (40 points max)
        # If predicted GENUINE, use real_probability
        # If predicted FAKE, use (1 - fake_probability)
        if result['prediction'] == 'GENUINE':
            ml_score = result['real_probability'] * 40
        else:
            ml_score = (1 - result['fake_probability']) * 40
        
        score += ml_score
        breakdown['ml_confidence'] = {
            'score': round(ml_score, 1),
            'max': 40,
            'description': 'ML model confidence in authenticity'
        }
        
        # 2. AI Detection (25 points max)
        # HUMAN-WRITTEN = full points, AI-GENERATED = 0 points
        ai_score = 0
        ai_detection = result.get('ai_detection', '')
        
        if 'HUMAN' in ai_detection.upper():
            ai_score = 25
        elif 'AI-GENERATED' in ai_detection.upper():
            ai_score = 0
        else:
            ai_score = 12.5  # Uncertain
        
        score += ai_score
        breakdown['ai_authenticity'] = {
            'score': round(ai_score, 1),
            'max': 25,
            'description': 'Human-written vs AI-generated'
        }
        
        # 3. Contextual Plausibility (15 points max)
        plausibility_score = 0
        plausibility = result.get('plausibility', '')
        
        if 'PLAUSIBLE' in plausibility.upper() and 'SUSPICIOUS' not in plausibility.upper():
            plausibility_score = 15
        elif 'SOMEWHAT' in plausibility.upper():
            plausibility_score = 10
        elif 'SUSPICIOUS' in plausibility.upper():
            plausibility_score = 0
        else:
            plausibility_score = 7.5  # No category provided
        
        score += plausibility_score
        breakdown['plausibility'] = {
            'score': round(plausibility_score, 1),
            'max': 15,
            'description': 'Claims match product category'
        }
        
        # 4. Review Quality & Detail (20 points max)
        quality_score = self._calculate_quality_score(review_text)
        score += quality_score
        breakdown['review_quality'] = {
            'score': round(quality_score, 1),
            'max': 20,
            'description': 'Detail richness and specificity'
        }
        
        # Final score (0-100)
        final_score = min(100, max(0, round(score)))
        
        # Determine rating and verdict
        rating = self._get_rating(final_score)
        verdict = self._get_verdict(final_score)
        
        return {
            'score': final_score,
            'rating': rating,
            'verdict': verdict,
            'breakdown': breakdown,
            'interpretation': self._get_interpretation(final_score)
        }
    
    def _calculate_quality_score(self, text):
        """Calculate review quality based on content analysis"""
        score = 0
        
        # Length (5 points)
        word_count = len(text.split())
        if word_count > 50:
            score += 5
        elif word_count > 20:
            score += 3
        elif word_count > 10:
            score += 1
        
        # Has specific details (5 points)
        has_numbers = bool(re.search(r'\d+', text))
        has_time_ref = bool(re.search(r'\b(months?|weeks?|days?|years?|hours?)\b', text.lower()))
        has_personal = bool(re.search(r'\b(i|my|me|we|our)\b', text.lower()))
        
        if has_numbers:
            score += 2
        if has_time_ref:
            score += 2
        if has_personal:
            score += 1
        
        # Balanced tone (5 points)
        has_positive = bool(re.search(r'\b(good|great|nice|love|excellent)\b', text.lower()))
        has_negative = bool(re.search(r'\b(but|however|could|should|issue|problem)\b', text.lower()))
        
        if has_positive and has_negative:
            score += 5  # Balanced = more credible
        elif has_positive or has_negative:
            score += 2
        
        # Not overly promotional (5 points)
        promo_words = ['amazing', 'perfect', 'best', 'awesome', 'incredible']
        promo_count = sum(1 for word in promo_words if word in text.lower())
        exclamation_count = text.count('!')
        
        if promo_count <= 1 and exclamation_count <= 2:
            score += 5
        elif promo_count <= 2 and exclamation_count <= 3:
            score += 2
        
        return min(20, score)
    
    def _get_rating(self, score):
        """Convert score to star rating"""
        if score >= 90:
            return 5
        elif score >= 75:
            return 4
        elif score >= 60:
            return 3
        elif score >= 40:
            return 2
        else:
            return 1
    
    def _get_verdict(self, score):
        """Get verdict based on score"""
        if score >= 85:
            return "HIGHLY CREDIBLE"
        elif score >= 70:
            return "CREDIBLE"
        elif score >= 55:
            return "MODERATELY CREDIBLE"
        elif score >= 40:
            return "QUESTIONABLE"
        else:
            return "NOT CREDIBLE"
    
    def _get_interpretation(self, score):
        """Get human-readable interpretation"""
        if score >= 85:
            return "This review appears highly trustworthy with strong authenticity signals."
        elif score >= 70:
            return "This review shows good credibility indicators and appears genuine."
        elif score >= 55:
            return "This review has mixed signals. Exercise moderate caution."
        elif score >= 40:
            return "This review shows several red flags. Approach with caution."
        else:
            return "This review has significant credibility issues. High likelihood of being fake."

# Singleton instance
_credibility_scorer = None

def get_credibility_scorer():
    """Get or create credibility scorer instance"""
    global _credibility_scorer
    if _credibility_scorer is None:
        _credibility_scorer = CredibilityScorer()
    return _credibility_scorer
