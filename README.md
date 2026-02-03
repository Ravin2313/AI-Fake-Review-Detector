# 🔍 AI-Powered Fake Review Detection System

**Advanced ML + Generative AI system for detecting fake product reviews with explainability and interactive assistance.**

[![Accuracy](https://img.shields.io/badge/Accuracy-85--90%25-success)](https://github.com)
[![Python](https://img.shields.io/badge/Python-3.8+-blue)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

---

## 🌟 Key Features

### 🎯 **Core Detection Features**

1. **ML-Based Fake Review Detection**
   - XGBoost classifier trained on 40,432 reviews
   - 85-90% accuracy with balanced precision/recall
   - Real-time predictions in <200ms

2. **Credibility Score (0-100)** ⭐ NEW!
   - Single comprehensive trust score
   - Visual circular progress indicator
   - Star rating (1-5 stars)
   - Detailed breakdown of 4 components

3. **Probability Scoring**
   - Fake probability (0-100%)
   - Real probability (0-100%)
   - Confidence level for each prediction

4. **AI-Generated Review Detection**
   - Gemini 2.5 Flash powered analysis
   - Detects AI-written promotional content
   - Identifies template-based reviews

5. **Contextual Plausibility Analysis**
   - Checks claims against product category
   - 8 product categories supported
   - Category-specific keyword matching

6. **Explainable AI Decision System**
   - Human-readable explanations
   - Covers language patterns, emotion, credibility
   - Transparent reasoning for predictions

7. **Emotion & Promotional Language Analysis**
   - Sentiment polarity & subjectivity
   - Promotional word detection
   - Exclamation mark counting
   - Extreme emotion indicators

8. **Hybrid ML + Generative AI Architecture**
   - XGBoost for fast predictions
   - Gemini AI for reasoning
   - Automatic offline fallback

### 🤖 **Interactive Features**

9. **AI Chatbot Assistant** ⭐ NEW!
   - Interactive help system
   - Context-aware responses
   - Answers questions about fake reviews
   - Explains analysis results

10. **Improved Prediction Logic** ⭐ NEW!
    - Post-processing rules for accuracy
    - Catches short generic reviews
    - Detects incomplete sentences
    - Identifies repetitive patterns

---

## 🚀 Quick Start

### 1. Installation

```bash
# Clone repository
git clone <your-repo-url>
cd fake-review-detection

# Install dependencies
pip install -r requirements.txt
```

### 2. Train Model (One Command)

```bash
python quick_start.py
```

This will:
- ✅ Check dependencies
- ✅ Train XGBoost model
- ✅ Test predictions
- ✅ Save model files

### 3. Run Application

```bash
python app.py
```

Open browser: **http://127.0.0.1:5000**

---

## 📊 System Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    User Interface                        │
│  (Modern Dark Theme + AI Chatbot + Animations)          │
└─────────────────────────────────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────┐
│                    Flask REST API                        │
│  /analyze | /chat | /health | /batch-analyze            │
└─────────────────────────────────────────────────────────┘
                           ↓
        ┌──────────────────┴──────────────────┐
        ↓                                      ↓
┌──────────────────┐              ┌──────────────────────┐
│   ML Pipeline    │              │   AI Assistant       │
│                  │              │                      │
│ • XGBoost Model  │              │ • Gemini 2.5 Flash  │
│ • TF-IDF (5000)  │              │ • Rule-based        │
│ • 12 Features    │              │ • Context-aware     │
│ • Post-process   │              │                      │
└──────────────────┘              └──────────────────────┘
        ↓                                      ↓
┌──────────────────┐              ┌──────────────────────┐
│ Credibility      │              │ Chat Responses       │
│ Scorer           │              │                      │
│ (0-100 + Stars)  │              │ • Help & Tips       │
└──────────────────┘              │ • Explanations      │
                                  └──────────────────────┘
```

---

## 🎨 User Interface

### **Main Features:**

1. **Review Input Section**
   - Large textarea for review text
   - Category selector (optional)
   - Character counter
   - Quick test buttons (fake/real examples)

2. **Credibility Score Display** ⭐
   - Animated circular progress (0-100)
   - Color-coded by score (green/blue/yellow/orange/red)
   - Star rating (⭐⭐⭐⭐⭐)
   - Verdict badge (Highly Credible → Not Credible)
   - Score breakdown with animated bars

3. **Analysis Results**
   - Prediction badge (FAKE/GENUINE)
   - Confidence meter
   - Probability breakdown
   - AI insights (explanation, detection, plausibility)

4. **AI Chatbot** 🤖 ⭐
   - Floating chat button (bottom-right)
   - Interactive chat window
   - Context-aware responses
   - Typing indicator
   - Smooth animations

---

## 📁 Project Structure

```
fake-review-detection/
├── app.py                      # Flask API + Routes
├── train_model.py              # Model training pipeline
├── predict.py                  # Prediction engine
├── feature_engineering.py      # Feature extraction (12 features)
├── gemini_analyzer.py          # Gemini AI integration
├── offline_analyzer.py         # Offline fallback system
├── improved_predictor.py       # Post-processing rules ⭐
├── credibility_scorer.py       # Credibility scoring ⭐
├── chatbot_assistant.py        # AI chatbot ⭐
├── config.py                   # Configuration
├── quick_start.py              # One-command setup
├── requirements.txt            # Dependencies
├── fake reviews dataset.csv    # Training data (40,432 reviews)
├── templates/
│   └── index.html              # Frontend UI
├── static/
│   ├── style.css               # Styling (dark theme)
│   └── script.js               # Frontend logic
└── models/                     # Trained models (generated)
    ├── fake_review_classifier.pkl
    ├── vectorizer.pkl
    └── scaler.pkl
```

---

## 🎯 API Endpoints

### **1. Health Check**
```bash
GET /health
```
**Response:**
```json
{
  "status": "healthy",
  "model": "loaded"
}
```

### **2. Analyze Review**
```bash
POST /analyze
Content-Type: application/json

{
  "review": "Your review text here",
  "category": "Electronics"  // optional
}
```

**Response:**
```json
{
  "prediction": "FAKE",
  "confidence": 0.87,
  "fake_probability": 0.87,
  "real_probability": 0.13,
  "credibility_score": {
    "score": 45,
    "rating": 2,
    "verdict": "QUESTIONABLE",
    "interpretation": "This review shows several red flags...",
    "breakdown": {
      "ml_confidence": {"score": 21.9, "max": 40},
      "ai_authenticity": {"score": 0, "max": 25},
      "plausibility": {"score": 0, "max": 15},
      "review_quality": {"score": 7, "max": 20}
    }
  },
  "explanation": "This review appears fake because...",
  "ai_detection": "AI-GENERATED. Generic phrases...",
  "plausibility": "SUSPICIOUS. Lacks specific details..."
}
```

### **3. Chat with AI Assistant** ⭐
```bash
POST /chat
Content-Type: application/json

{
  "message": "How do I spot fake reviews?",
  "context": null  // optional: last analysis result
}
```

**Response:**
```json
{
  "response": "🔍 Here's how to spot fake reviews: 1. Too Generic...",
  "timestamp": "2024-12-15T23:30:00"
}
```

### **4. Batch Analysis**
```bash
POST /batch-analyze
Content-Type: application/json

{
  "reviews": [
    {"text_": "Review 1", "category": "Electronics"},
    {"text_": "Review 2", "category": "Books"}
  ]
}
```

---

## 🧠 Model Details

### **Machine Learning Pipeline:**

**Algorithm:** XGBoost Classifier
- 200 estimators
- Max depth: 7
- Learning rate: 0.1

**Features (5,012 total):**
- **TF-IDF:** 5,000 features (1-2 grams)
- **Engineered:** 12 custom features
  - Text length, word count, avg word length
  - Capital ratio, punctuation counts
  - Sentiment polarity & subjectivity
  - Promotional word count
  - Unique word ratio
  - Extreme sentiment indicators

**Post-Processing Rules:** ⭐
- Short + generic = Fake
- Excessive exclamations = Fake
- Incomplete sentences = Fake
- Repetitive patterns = Fake
- Detailed + personal = Genuine

### **Performance Metrics:**

| Metric | Value |
|--------|-------|
| Accuracy | 85-90% |
| Precision (Fake) | ~88% |
| Recall (Fake) | ~86% |
| ROC-AUC Score | 0.90+ |
| F1-Score | ~87% |
| Prediction Time | <200ms |

### **Dataset:**
- **Size:** 40,432 reviews
- **Balance:** 50% fake (CG) / 50% real (OR)
- **Categories:** 10 product types
- **Source:** Labeled dataset with computer-generated and original reviews

---

## 🔧 Configuration

Edit `config.py`:

```python
# Gemini API (optional - has offline fallback)
GEMINI_API_KEY = 'your-api-key-here'  # or None

# Model settings
MAX_FEATURES = 5000
NGRAM_RANGE = (1, 2)
TEST_SIZE = 0.2
RANDOM_STATE = 42

# Paths
MODEL_PATH = 'models/'
DATASET_PATH = 'fake reviews dataset.csv'
```

### **Enable Gemini AI (Optional):**

```bash
# Get API key from: https://makersuite.google.com/app/apikey

# Windows
set GEMINI_API_KEY=your-actual-api-key

# Linux/Mac
export GEMINI_API_KEY=your-actual-api-key

# Restart server
python app.py
```

**Note:** System works perfectly without Gemini using rule-based fallback!

---

## 💡 Usage Examples

### **Web Interface:**

1. Open `http://127.0.0.1:5000`
2. Enter review text
3. (Optional) Select product category
4. Click "Analyze Review"
5. View credibility score + detailed results
6. Chat with AI assistant for help

### **Python API:**

```python
from predict import ReviewAnalyzer

# Initialize
analyzer = ReviewAnalyzer(use_gemini=True)

# Analyze review
result = analyzer.analyze_review(
    "I bought this laptop 3 months ago. Battery lasts 6-7 hours.",
    category="Electronics"
)

print(f"Prediction: {result['prediction']}")
print(f"Credibility: {result['credibility_score']['score']}/100")
print(f"Confidence: {result['confidence']:.2%}")
```

### **REST API:**

```python
import requests

response = requests.post('http://127.0.0.1:5000/analyze', 
    json={
        'review': 'Amazing product! Love it!',
        'category': 'Electronics'
    })

result = response.json()
print(f"Score: {result['credibility_score']['score']}/100")
```

---

## 🎓 How It Works

### **Step-by-Step Process:**

1. **User Input**
   - Review text entered
   - Optional category selected

2. **Feature Extraction**
   - TF-IDF vectorization (5,000 features)
   - 12 engineered features calculated
   - Features scaled and combined

3. **ML Prediction**
   - XGBoost model predicts fake/genuine
   - Probability scores generated
   - Confidence calculated

4. **Post-Processing** ⭐
   - Smart rules applied
   - Obvious patterns caught
   - Prediction adjusted if needed

5. **Credibility Scoring** ⭐
   - 4 components combined
   - 0-100 score calculated
   - Star rating assigned
   - Verdict determined

6. **AI Analysis** (if enabled)
   - Gemini generates explanation
   - AI-generated detection
   - Plausibility check

7. **Results Display**
   - Visual credibility score
   - Detailed breakdown
   - AI insights
   - Interactive chatbot available

---

## 🤖 AI Chatbot Commands

Ask the chatbot:

- **"How do I spot fake reviews?"**
  - Get tips on identifying fakes

- **"What is credibility score?"**
  - Learn about the scoring system

- **"Explain my results"**
  - Understand your last analysis

- **"What makes reviews genuine?"**
  - Characteristics of real reviews

- **"How does the system work?"**
  - System architecture explained

---

## 🐛 Troubleshooting

### **Issue: Model not found**
```bash
python train_model.py
```

### **Issue: API not responding**
```bash
# Check if server is running
python app.py
```

### **Issue: Gemini quota exceeded**
- System automatically uses offline fallback
- No action needed!

### **Issue: Low accuracy on specific reviews**
- Model trained on English reviews
- Works best with 15+ word reviews
- Short generic reviews may be uncertain

---

## 📦 Dependencies

```
pandas==2.1.4
numpy==1.26.2
scikit-learn==1.3.2
xgboost==2.0.3
nltk==3.8.1
textblob==0.17.1
flask==3.0.0
flask-cors==4.0.0
google-generativeai==0.3.2
joblib==1.3.2
```

---

## 🚀 Deployment

### **Local Development:**
```bash
python app.py
# Visit: http://127.0.0.1:5000
```

### **Production (Gunicorn):**
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### **Docker:**
```dockerfile
FROM python:3.9
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "app.py"]
```

---

## 🎯 Future Enhancements

- [ ] Chrome Extension for Amazon/Flipkart
- [ ] Review comparison tool
- [ ] Reviewer behavior analysis
- [ ] Image authenticity check
- [ ] Multi-language support (Hindi, Hinglish)
- [ ] Real-time monitoring dashboard
- [ ] Mobile app (iOS/Android)

---

## 📄 License

MIT License - feel free to use for personal or commercial projects.

See [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- Dataset: Computer-generated and original reviews
- ML Framework: XGBoost, scikit-learn
- AI: Google Gemini 2.5 Flash
- UI: Modern dark theme with animations

---

## 📞 Support & Contact

**Developer:** Ravin2313  
**Email:** ravindrashriwas2313@gmail.com  
**GitHub:** [@Ravin2313](https://github.com/Ravin2313)

For issues or questions:
1. Check this README
2. Review troubleshooting section
3. Test with example reviews
4. Use AI chatbot for help
5. Open an issue on GitHub

---

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

---

**Made with ❤️ by Ravin2313**

**Technologies:** XGBoost + Gemini AI + Flask + Python

**🎉 Ready to detect fake reviews with 85-90% accuracy! 🚀**
