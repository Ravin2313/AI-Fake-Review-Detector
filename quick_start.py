"""
Quick Start Script - Train and Test in One Go
"""
import os
import sys

def main():
    print("=" * 70)
    print("🚀 FAKE REVIEW DETECTION - QUICK START")
    print("=" * 70)
    
    # Step 1: Install dependencies
    print("\n📦 Step 1: Checking dependencies...")
    try:
        import pandas
        import sklearn
        import xgboost
        import nltk
        print("✅ All dependencies installed!")
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("\nPlease run: pip install -r requirements.txt")
        return
    
    # Step 2: Train model
    print("\n🧠 Step 2: Training model...")
    print("-" * 70)
    try:
        from train_model import main as train_main
        train_main()
    except Exception as e:
        print(f"❌ Training failed: {e}")
        return
    
    # Step 3: Test predictions
    print("\n🔍 Step 3: Testing predictions...")
    print("-" * 70)
    try:
        from predict import main as predict_main
        predict_main()
    except Exception as e:
        print(f"❌ Prediction failed: {e}")
        return
    
    # Step 4: Instructions
    print("\n" + "=" * 70)
    print("✅ SETUP COMPLETE!")
    print("=" * 70)
    print("\n📝 Next Steps:")
    print("   1. Run API: python app.py")
    print("   2. Test endpoint: curl -X POST http://localhost:5000/analyze \\")
    print("      -H 'Content-Type: application/json' \\")
    print("      -d '{\"review\": \"Amazing product! Love it!\"}'")
    print("\n   3. (Optional) Set Gemini API key for advanced features:")
    print("      set GEMINI_API_KEY=your-api-key")
    print("\n" + "=" * 70)

if __name__ == "__main__":
    main()
