# PersonaFlow AI — Generative Omnichannel Marketing Studio

**PersonaFlow AI** is a state-of-the-art Generative AI Marketing Studio prototype that transforms first-party customer intent signals into personalized, multi-channel marketing campaigns (Email, Web Hero Banners, and Conversational AI).

---

## 🔑 Environment Variables & API Key Setup

1. Create or open the [`.env`](file:///c:/Users/bashi/OneDrive/Desktop/internnship%20project/.env) file in the root directory:
   ```env
   # Google Gemini API Key (Get a free key at https://aistudio.google.com/)
   GEMINI_API_KEY=your_actual_gemini_api_key_here

   # Default LLM Model
   GEMINI_MODEL=gemini-2.5-flash

   # Port Configurations
   STREAMLIT_PORT=8501
   WEB_PORT=3000
   ```

2. When you start the application, the API key in `.env` is **automatically loaded** into the backend and UI.

---

## 🚀 How to Run

### Option 1: Double-Click Batch File (Windows)
Simply double-click the [`run.bat`](file:///c:/Users/bashi/OneDrive/Desktop/internnship%20project/run.bat) file in this directory.

### Option 2: Python Unified Launcher (Cross-Platform)
Runs both the **Streamlit Dashboard** and the **HTML5 Studio** simultaneously:
```bash
python run_unified.py
```
- **Unified Streamlit App:** [http://localhost:8501](http://localhost:8501)
- **HTML5 Web Creative Studio:** [http://localhost:3000](http://localhost:3000)

### Option 2: Run Streamlit Standalone
```bash
streamlit run app.py
```

### Option 3: Run Web Studio Standalone
```bash
python -m http.server 3000
```

---

## 🌟 Key Features

1. **Google Gemini 2.5 LLM Engine**:
   - Automated environment key loading via `.env` with fallback to smart context simulator.
2. **AI Multilingual Localization**:
   - 1-click translation & cultural adaptation (English, Hindi, Spanish, French, German, Japanese).
3. **AI Performance & CTR Forecaster**:
   - Automated conversion prediction (Predicted Open Rate %, CTR %, Sentiment Match).
4. **AI Copilot Quick-Shift Chips**:
   - 1-click prompt modifiers: *Urgency / FOMO*, *VIP Luxury*, *Shorter & Punchier*, *Eco & Sustainable*.
5. **Multi-Channel Delivery**:
   - 📧 **Personalized Email** (Subject, Preheader, Body, CTA).
   - 🌐 **Dynamic Web Hero Banner** (Headline, Eyebrow, Image prompt).
   - 💬 **Conversational AI Agent** (Interactive live chat simulator sandbox).
6. **AI Brand Safety & Compliance**:
   - Automated brand voice alignment and 1st-party consent audit check.
7. **Export & Handoff**:
   - Download campaign payloads in **JSON** (Klaviyo/Braze format) and **Markdown**.
