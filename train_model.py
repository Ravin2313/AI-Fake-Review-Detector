import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score, roc_auc_score
from xgboost import XGBClassifier
import joblib
import os
from feature_engineering import FeatureExtractor
import config

class FakeReviewDetector:
    """Main model for fake review detection"""
    
    def __init__(self):
        self.vectorizer = TfidfVectorizer(
            max_features=config.MAX_FEATURES,
            ngram_range=config.NGRAM_RANGE,
            stop_words='english'
        )
        self.feature_extractor = FeatureExtractor()
        self.scaler = StandardScaler()
        self.model = None
        
    def prepare_features(self, df, fit=False):
        """Prepare combined features: TF-IDF + engineered features"""
        # TF-IDF features
        if fit:
            tfidf_features = self.vectorizer.fit_transform(df['text_'])
        else:
            tfidf_features = self.vectorizer.transform(df['text_'])
        
        # Engineered features
        engineered_features = self.feature_extractor.extract_batch(df['text_'])
        
        # Scale engineered features
        if fit:
            engineered_scaled = self.scaler.fit_transform(engineered_features)
        else:
            engineered_scaled = self.scaler.transform(engineered_features)
        
        # Combine features
        combined_features = np.hstack([
            tfidf_features.toarray(),
            engineered_scaled
        ])
        
        return combined_features
    
    def train(self, X_train, y_train):
        """Train the model"""
        print("Training XGBoost model...")
        self.model = XGBClassifier(
            n_estimators=200,
            max_depth=7,
            learning_rate=0.1,
            random_state=config.RANDOM_STATE,
            eval_metric='logloss'
        )
        self.model.fit(X_train, y_train)
        print("Training completed!")
    
    def predict(self, X):
        """Predict with probability scores"""
        predictions = self.model.predict(X)
        probabilities = self.model.predict_proba(X)
        return predictions, probabilities
    
    def save_model(self):
        """Save trained model and preprocessors"""
        os.makedirs(config.MODEL_PATH, exist_ok=True)
        joblib.dump(self.model, config.ML_MODEL_PATH)
        joblib.dump(self.vectorizer, config.VECTORIZER_PATH)
        joblib.dump(self.scaler, config.SCALER_PATH)
        print(f"Model saved to {config.MODEL_PATH}")
    
    def load_model(self):
        """Load trained model and preprocessors"""
        self.model = joblib.load(config.ML_MODEL_PATH)
        self.vectorizer = joblib.load(config.VECTORIZER_PATH)
        self.scaler = joblib.load(config.SCALER_PATH)
        print("Model loaded successfully!")

def main():
    """Main training pipeline"""
    print("=" * 60)
    print("FAKE REVIEW DETECTION - MODEL TRAINING")
    print("=" * 60)
    
    # Load dataset
    print("\n1. Loading dataset...")
    df = pd.read_csv(config.DATASET_PATH)
    print(f"   Total samples: {len(df)}")
    print(f"   Fake (CG): {sum(df['label'] == 'CG')}")
    print(f"   Real (OR): {sum(df['label'] == 'OR')}")
    
    # Convert labels to binary
    df['label_binary'] = (df['label'] == 'CG').astype(int)
    
    # Split dataset
    print("\n2. Splitting dataset...")
    X_train_df, X_test_df, y_train, y_test = train_test_split(
        df[['text_']],
        df['label_binary'],
        test_size=config.TEST_SIZE,
        random_state=config.RANDOM_STATE,
        stratify=df['label_binary']
    )
    print(f"   Training samples: {len(X_train_df)}")
    print(f"   Testing samples: {len(X_test_df)}")
    
    # Initialize detector
    print("\n3. Extracting features...")
    detector = FakeReviewDetector()
    
    # Prepare features
    X_train = detector.prepare_features(X_train_df, fit=True)
    X_test = detector.prepare_features(X_test_df, fit=False)
    print(f"   Feature dimensions: {X_train.shape[1]}")
    
    # Train model
    print("\n4. Training model...")
    detector.train(X_train, y_train)
    
    # Evaluate
    print("\n5. Evaluating model...")
    y_pred, y_proba = detector.predict(X_test)
    
    accuracy = accuracy_score(y_test, y_pred)
    roc_auc = roc_auc_score(y_test, y_proba[:, 1])
    
    print(f"\n   Accuracy: {accuracy:.4f}")
    print(f"   ROC-AUC Score: {roc_auc:.4f}")
    
    print("\n   Classification Report:")
    print(classification_report(y_test, y_pred, target_names=['Real', 'Fake']))
    
    print("\n   Confusion Matrix:")
    cm = confusion_matrix(y_test, y_pred)
    print(f"   True Negatives (Real): {cm[0][0]}")
    print(f"   False Positives: {cm[0][1]}")
    print(f"   False Negatives: {cm[1][0]}")
    print(f"   True Positives (Fake): {cm[1][1]}")
    
    # Save model
    print("\n6. Saving model...")
    detector.save_model()
    
    print("\n" + "=" * 60)
    print("TRAINING COMPLETED SUCCESSFULLY!")
    print("=" * 60)

if __name__ == "__main__":
    main()
