"""
Improved prediction logic with post-processing rules
"""
import re

def apply_post_processing_rules(result, review_text):
    """
    Apply business rules to improve prediction accuracy
    Adjusts ML prediction based on obvious patterns
    """
    original_prediction = result['prediction']
    original_confidence = result['confidence']
    
    # Rule 1: Very short reviews (<15 words) with generic language
    word_count = len(review_text.split())
    generic_words = ['amazing', 'perfect', 'best', 'great', 'love', 'excellent', 'awesome']
    generic_count = sum(1 for word in generic_words if word.lower() in review_text.lower())
    
    if word_count < 15 and generic_count >= 2:
        # Likely fake - too short and too generic
        result['prediction'] = 'FAKE'
        result['fake_probability'] = max(0.7, result['fake_probability'])
        result['real_probability'] = 1 - result['fake_probability']
        result['confidence'] = result['fake_probability']
        result['adjustment'] = 'Short + Generic = Likely Fake'
    
    # Rule 2: Only exclamations and generic praise
    exclamation_count = review_text.count('!')
    if exclamation_count >= 3 and word_count < 20 and generic_count >= 2:
        result['prediction'] = 'FAKE'
        result['fake_probability'] = max(0.75, result['fake_probability'])
        result['real_probability'] = 1 - result['fake_probability']
        result['confidence'] = result['fake_probability']
        result['adjustment'] = 'Excessive exclamations + Generic = Fake'
    
    # Rule 3: Repetitive patterns (AI glitch)
    words = review_text.lower().split()
    if len(words) > 10:
        # Check for word repetition
        word_freq = {}
        for word in words:
            if len(word) > 3:  # Ignore short words
                word_freq[word] = word_freq.get(word, 0) + 1
        
        max_repetition = max(word_freq.values()) if word_freq else 0
        if max_repetition >= 5:  # Same word 5+ times
            result['prediction'] = 'FAKE'
            result['fake_probability'] = 0.95
            result['real_probability'] = 0.05
            result['confidence'] = 0.95
            result['adjustment'] = 'Repetitive pattern detected (AI glitch)'
    
    # Rule 4: Incomplete sentences
    if review_text.strip().endswith(('a few', 'and', 'but', 'or', 'the', 'a', 'an')):
        result['prediction'] = 'FAKE'
        result['fake_probability'] = max(0.7, result['fake_probability'])
        result['real_probability'] = 1 - result['fake_probability']
        result['confidence'] = result['fake_probability']
        result['adjustment'] = 'Incomplete sentence = Likely Fake'
    
    # Rule 5: Has specific details = more credible
    has_numbers = bool(re.search(r'\d+', review_text))
    has_time = bool(re.search(r'\b(months?|weeks?|days?|years?)\b', review_text.lower()))
    has_personal = bool(re.search(r'\b(i|my|me|we|our)\b', review_text.lower()))
    
    if has_numbers and has_time and has_personal and word_count > 30:
        # Strong genuine signals
        if result['prediction'] == 'FAKE' and result['fake_probability'] < 0.8:
            # Override if not strongly fake
            result['prediction'] = 'GENUINE'
            result['real_probability'] = max(0.7, result['real_probability'])
            result['fake_probability'] = 1 - result['real_probability']
            result['confidence'] = result['real_probability']
            result['adjustment'] = 'Detailed + Personal + Specific = Likely Genuine'
    
    # Log if prediction changed
    if original_prediction != result['prediction']:
        result['prediction_changed'] = True
        result['original_prediction'] = original_prediction
        result['original_confidence'] = float(original_confidence)
    
    return result
