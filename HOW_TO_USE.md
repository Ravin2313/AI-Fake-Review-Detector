# 📖 How to Use - Quick Guide

## 🎯 For First Time Users

### Step 1: Install
```bash
pip install -r requirements.txt
```

### Step 2: Train & Run
```bash
python quick_start.py
```

### Step 3: Open Browser
```
http://127.0.0.1:5000
```

**That's it! 🎉**

---

## 🔄 Daily Usage

### Start Server
```bash
python app.py
```

### Use Web Interface
1. Open http://127.0.0.1:5000
2. Paste review text
3. Click "Analyze Review"
4. Get results instantly

---

## 🔧 Advanced Usage

### Retrain Model
```bash
python train_model.py
```

### Use API Programmatically
```python
import requests

response = requests.post('http://127.0.0.1:5000/analyze', 
    json={'review': 'Your review here'})
    
result = response.json()
print(result['prediction'])  # FAKE or GENUINE
print(result['confidence'])  # 0.0 to 1.0
```

### Enable Gemini AI
```bash
# Windows
set GEMINI_API_KEY=your-api-key

# Linux/Mac
export GEMINI_API_KEY=your-api-key

# Restart server
python app.py
```

---

## 📁 Important Files

**Core Files (Don't Delete):**
- `app.py` - Main application
- `train_model.py` - Model training
- `predict.py` - Prediction logic
- `config.py` - Settings
- `models/` - Trained models
- `fake reviews dataset.csv` - Training data

**Frontend:**
- `templates/index.html` - Web UI
- `static/style.css` - Styling
- `static/script.js` - Frontend logic

**Optional:**
- `quick_start.py` - Easy setup
- `gemini_analyzer.py` - AI explanations
- `offline_analyzer.py` - Fallback system

---

## 🎨 Web Interface Tips

- **Quick Tests:** Use "Fake Example" / "Real Example" buttons
- **Category:** Add product category for better insights
- **Keyboard:** Press Ctrl+Enter to analyze
- **Mobile:** Works on phones too!

---

## 🐛 Common Issues

**"Model not found"**
→ Run: `python train_model.py`

**"Port already in use"**
→ Close other Flask apps or change port in app.py

**"Gemini quota exceeded"**
→ No problem! System uses offline fallback automatically

---

## 📊 Understanding Results

**Prediction:**
- FAKE = Likely fake review
- GENUINE = Likely real review

**Confidence:**
- 90-100% = Very confident
- 70-90% = Confident
- 50-70% = Uncertain

**Probabilities:**
- Fake Probability: Chance it's fake
- Real Probability: Chance it's real
- Always add up to 100%

---

## 💡 Best Practices

1. ✅ Train model once, use many times
2. ✅ Keep models/ folder safe
3. ✅ Use category field when possible
4. ✅ Longer reviews = better accuracy
5. ✅ Retrain periodically with new data

---

**Need help? Check README.md for full documentation.**
