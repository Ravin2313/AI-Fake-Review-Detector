import os

# API Configuration
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', 'AIzaSyCBZZQ8SZoU-sAuK88ZhsDkogZXHRDKcTg')

# Model Configuration
MODEL_PATH = 'models/'
VECTORIZER_PATH = 'models/vectorizer.pkl'
ML_MODEL_PATH = 'models/fake_review_classifier.pkl'
SCALER_PATH = 'models/scaler.pkl'

# Dataset Configuration
DATASET_PATH = 'fake reviews dataset.csv'
TEST_SIZE = 0.2
RANDOM_STATE = 42

# Feature Engineering
MAX_FEATURES = 5000
NGRAM_RANGE = (1, 2)

# Model Parameters
CONFIDENCE_THRESHOLD = 0.7
