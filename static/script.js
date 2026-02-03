// API Configuration
const API_URL = 'http://127.0.0.1:5000';

// DOM Elements
const reviewTextarea = document.getElementById('review');
const categorySelect = document.getElementById('category');
const analyzeBtn = document.getElementById('analyzeBtn');
const resultsSection = document.getElementById('resultsSection');
const loadingSpinner = document.getElementById('loadingSpinner');
const errorMessage = document.getElementById('errorMessage');
const charCount = document.getElementById('charCount');
const analyzeAnotherBtn = document.getElementById('analyzeAnother');

// Test Examples
const examples = {
    fake: "This product is absolutely amazing! Best purchase ever! Love it so much! Perfect! Highly recommend! Five stars!",
    real: "I bought this laptop 3 months ago for my office work. The battery life is around 6-7 hours which is decent. Screen quality is good but speakers could be better. The keyboard is comfortable for long typing sessions. Overall satisfied with the purchase considering the price point."
};

// Character Counter
reviewTextarea.addEventListener('input', () => {
    charCount.textContent = reviewTextarea.value.length;
});

// Quick Test Buttons
document.querySelectorAll('.btn-test').forEach(btn => {
    btn.addEventListener('click', () => {
        const type = btn.dataset.type;
        reviewTextarea.value = examples[type];
        charCount.textContent = examples[type].length;
        reviewTextarea.focus();
    });
});

// Analyze Button
analyzeBtn.addEventListener('click', analyzeReview);

// Analyze Another Button
analyzeAnotherBtn.addEventListener('click', () => {
    resultsSection.style.display = 'none';
    document.querySelector('.input-section').style.display = 'block';
    reviewTextarea.value = '';
    categorySelect.value = '';
    charCount.textContent = '0';
    reviewTextarea.focus();
});

// Main Analysis Function
async function analyzeReview() {
    const reviewText = reviewTextarea.value.trim();
    
    // Validation
    if (!reviewText) {
        showError('Please enter a review to analyze');
        return;
    }
    
    if (reviewText.length < 10) {
        showError('Review is too short. Please enter at least 10 characters.');
        return;
    }
    
    // Hide previous results and errors
    hideError();
    resultsSection.style.display = 'none';
    document.querySelector('.input-section').style.display = 'none';
    loadingSpinner.style.display = 'block';
    
    try {
        // Make API request
        const response = await fetch(`${API_URL}/analyze`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                review: reviewText,
                category: categorySelect.value || null
            })
        });
        
        if (!response.ok) {
            throw new Error(`API Error: ${response.status}`);
        }
        
        const result = await response.json();
        
        // Store for chatbot context
        storeAnalysisContext(result);
        
        // Display results
        displayResults(result);
        
    } catch (error) {
        console.error('Error:', error);
        showError('Failed to analyze review. Please make sure the API server is running.');
        document.querySelector('.input-section').style.display = 'block';
    } finally {
        loadingSpinner.style.display = 'none';
    }
}

// Display Results
function displayResults(result) {
    // Show results section
    resultsSection.style.display = 'block';
    
    // Credibility Score (NEW!)
    if (result.credibility_score) {
        displayCredibilityScore(result.credibility_score);
    }
    
    // Prediction Badge
    const predictionBadge = document.getElementById('predictionBadge');
    const isFake = result.prediction === 'FAKE';
    predictionBadge.className = `prediction-badge ${isFake ? 'fake' : 'genuine'}`;
    predictionBadge.innerHTML = `
        <i class="fas fa-${isFake ? 'exclamation-triangle' : 'check-circle'}"></i>
        ${result.prediction}
    `;
    
    // Confidence Score
    const confidence = (result.confidence * 100).toFixed(1);
    document.getElementById('confidenceValue').textContent = `${confidence}%`;
    document.getElementById('confidenceBar').style.width = `${confidence}%`;
    
    // Probability Breakdown
    const fakeProb = (result.fake_probability * 100).toFixed(1);
    const realProb = (result.real_probability * 100).toFixed(1);
    
    document.getElementById('fakeProb').textContent = `${fakeProb}%`;
    document.getElementById('fakeBar').style.width = `${fakeProb}%`;
    
    document.getElementById('realProb').textContent = `${realProb}%`;
    document.getElementById('realBar').style.width = `${realProb}%`;
    
    // AI Insights (if available)
    const aiInsights = document.getElementById('aiInsights');
    if (result.explanation || result.ai_detection || result.plausibility) {
        aiInsights.style.display = 'block';
        
        if (result.explanation) {
            document.getElementById('explanation').textContent = result.explanation;
        }
        
        if (result.ai_detection) {
            document.getElementById('aiDetection').textContent = result.ai_detection;
        }
        
        if (result.plausibility) {
            const plausibilityCard = document.getElementById('plausibilityCard');
            plausibilityCard.style.display = 'block';
            document.getElementById('plausibility').textContent = result.plausibility;
        }
    } else {
        aiInsights.style.display = 'none';
    }
    
    // Scroll to results
    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

// Error Handling
function showError(message) {
    errorMessage.style.display = 'flex';
    document.getElementById('errorText').textContent = message;
    errorMessage.scrollIntoView({ behavior: 'smooth' });
    
    setTimeout(() => {
        hideError();
    }, 5000);
}

function hideError() {
    errorMessage.style.display = 'none';
}

// Display Credibility Score with Animations
function displayCredibilityScore(credibility) {
    const score = credibility.score;
    const rating = credibility.rating;
    const verdict = credibility.verdict;
    const interpretation = credibility.interpretation;
    const breakdown = credibility.breakdown;
    
    // Animate score number
    animateNumber('credibilityScore', 0, score, 2000);
    
    // Animate circular progress
    const circumference = 2 * Math.PI * 85;
    const offset = circumference - (score / 100) * circumference;
    const scoreRing = document.getElementById('scoreRing');
    scoreRing.style.strokeDashoffset = offset;
    
    // Color based on score
    if (score >= 85) {
        scoreRing.style.stroke = '#10b981'; // Green
    } else if (score >= 70) {
        scoreRing.style.stroke = '#3b82f6'; // Blue
    } else if (score >= 55) {
        scoreRing.style.stroke = '#f59e0b'; // Yellow
    } else if (score >= 40) {
        scoreRing.style.stroke = '#f97316'; // Orange
    } else {
        scoreRing.style.stroke = '#ef4444'; // Red
    }
    
    // Display star rating
    const stars = '⭐'.repeat(rating);
    document.getElementById('credibilityRating').textContent = stars;
    
    // Display verdict
    const verdictEl = document.getElementById('credibilityVerdict');
    verdictEl.textContent = verdict;
    verdictEl.className = 'verdict-badge ' + getVerdictClass(verdict);
    
    // Display interpretation
    document.getElementById('credibilityInterpretation').textContent = interpretation;
    
    // Display breakdown with animations
    setTimeout(() => {
        displayBreakdown('mlBar', 'mlScore', breakdown.ml_confidence);
        displayBreakdown('aiBar', 'aiScore', breakdown.ai_authenticity);
        displayBreakdown('plausBar', 'plausScore', breakdown.plausibility);
        displayBreakdown('qualityBar', 'qualityScore', breakdown.review_quality);
    }, 500);
}

function animateNumber(elementId, start, end, duration) {
    const element = document.getElementById(elementId);
    const range = end - start;
    const increment = range / (duration / 16);
    let current = start;
    
    const timer = setInterval(() => {
        current += increment;
        if (current >= end) {
            current = end;
            clearInterval(timer);
        }
        element.textContent = Math.round(current);
    }, 16);
}

function displayBreakdown(barId, scoreId, data) {
    const bar = document.getElementById(barId);
    const scoreEl = document.getElementById(scoreId);
    
    const percentage = (data.score / data.max) * 100;
    bar.style.width = percentage + '%';
    scoreEl.textContent = `${data.score}/${data.max}`;
}

function getVerdictClass(verdict) {
    if (verdict.includes('HIGHLY')) return 'highly-credible';
    if (verdict === 'CREDIBLE') return 'credible';
    if (verdict.includes('MODERATE')) return 'moderate';
    if (verdict === 'QUESTIONABLE') return 'questionable';
    return 'not-credible';
}

// Enter key to submit
reviewTextarea.addEventListener('keydown', (e) => {
    if (e.ctrlKey && e.key === 'Enter') {
        analyzeReview();
    }
});

// Chatbot functionality
const chatbotToggle = document.getElementById('chatbotToggle');
const chatbotWindow = document.getElementById('chatbotWindow');
const chatbotClose = document.getElementById('chatbotClose');
const chatInput = document.getElementById('chatInput');
const chatSend = document.getElementById('chatSend');
const chatMessages = document.getElementById('chatMessages');

let lastAnalysisResult = null;

// Toggle chatbot
chatbotToggle.addEventListener('click', () => {
    chatbotWindow.style.display = chatbotWindow.style.display === 'none' ? 'flex' : 'none';
    if (chatbotWindow.style.display === 'flex') {
        chatInput.focus();
    }
});

chatbotClose.addEventListener('click', () => {
    chatbotWindow.style.display = 'none';
});

// Send message
async function sendChatMessage() {
    const message = chatInput.value.trim();
    if (!message) return;
    
    // Add user message
    addChatMessage(message, 'user');
    chatInput.value = '';
    
    // Show typing indicator
    const typingId = addTypingIndicator();
    
    try {
        // Send to API
        const response = await fetch(`${API_URL}/chat`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                message: message,
                context: lastAnalysisResult ? JSON.stringify(lastAnalysisResult) : null
            })
        });
        
        const data = await response.json();
        
        // Remove typing indicator
        removeTypingIndicator(typingId);
        
        // Add bot response
        addChatMessage(data.response, 'bot');
        
    } catch (error) {
        removeTypingIndicator(typingId);
        addChatMessage('Sorry, I encountered an error. Please try again.', 'bot');
    }
}

function addChatMessage(text, sender) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `chat-message ${sender}-message`;
    
    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.textContent = sender === 'bot' ? '🤖' : '👤';
    
    const content = document.createElement('div');
    content.className = 'message-content';
    
    // Convert markdown-style formatting
    const formattedText = text
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
        .replace(/\n/g, '<br>');
    
    content.innerHTML = formattedText;
    
    messageDiv.appendChild(avatar);
    messageDiv.appendChild(content);
    chatMessages.appendChild(messageDiv);
    
    // Scroll to bottom
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function addTypingIndicator() {
    const typingDiv = document.createElement('div');
    typingDiv.className = 'chat-message bot-message';
    typingDiv.id = 'typing-indicator';
    
    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.textContent = '🤖';
    
    const indicator = document.createElement('div');
    indicator.className = 'typing-indicator';
    indicator.innerHTML = '<div class="typing-dot"></div><div class="typing-dot"></div><div class="typing-dot"></div>';
    
    typingDiv.appendChild(avatar);
    typingDiv.appendChild(indicator);
    chatMessages.appendChild(typingDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
    
    return 'typing-indicator';
}

function removeTypingIndicator(id) {
    const indicator = document.getElementById(id);
    if (indicator) {
        indicator.remove();
    }
}

chatSend.addEventListener('click', sendChatMessage);
chatInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        sendChatMessage();
    }
});

// Store last analysis result for context
function storeAnalysisContext(result) {
    lastAnalysisResult = {
        prediction: result.prediction,
        confidence: result.confidence,
        credibility_score: result.credibility_score?.score
    };
}

// Check API health on load
window.addEventListener('load', async () => {
    try {
        const response = await fetch(`${API_URL}/health`);
        if (response.ok) {
            console.log('✅ API is healthy');
        }
    } catch (error) {
        console.warn('⚠️ API server not responding. Please start the server.');
    }
});
