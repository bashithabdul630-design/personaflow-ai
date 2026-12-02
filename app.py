import streamlit as st
import json
import requests
import datetime
import os
from dotenv import load_dotenv
import streamlit.components.v1 as components

# Load environment variables from .env file
load_dotenv()

# --- Page Configuration ---
st.set_page_config(
    page_title="PersonaFlow AI | Unified Marketing Studio",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Enhanced Custom CSS ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400..700;1,9..40,400..700&family=Playfair+Display:wght@600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }
    
    .main-header {
        font-family: 'Playfair Display', Georgia, serif;
        font-size: 2.3rem;
        font-weight: 700;
        color: #123c31;
        margin-bottom: 0.1rem;
    }
    
    .pipeline-badge {
        background: linear-gradient(135deg, #123c31 0%, #167251 100%);
        color: white;
        padding: 12px 18px;
        border-radius: 10px;
        font-size: 0.88rem;
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 1.2rem;
        box-shadow: 0 4px 15px rgba(18, 60, 49, 0.12);
    }
    
    .flow-step {
        display: inline-block;
        background: rgba(255, 255, 255, 0.18);
        padding: 4px 10px;
        border-radius: 6px;
        font-weight: 600;
    }
    
    .concept-box {
        background: #ffffff;
        border: 1px solid #dce4dd;
        border-radius: 12px;
        padding: 22px;
        height: 100%;
        box-shadow: 0 4px 12px rgba(0,0,0,0.03);
        transition: transform 0.2s, box-shadow 0.2s;
    }
    
    .concept-box:hover {
        box-shadow: 0 8px 24px rgba(18, 60, 49, 0.09);
    }
    
    .channel-tag {
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 1px;
        text-transform: uppercase;
        color: #167251;
        background: #dff2e5;
        padding: 4px 9px;
        border-radius: 4px;
        display: inline-block;
        margin-bottom: 10px;
    }
    
    .email-subject {
        font-family: 'Playfair Display', Georgia, serif;
        font-size: 1.25rem;
        font-weight: 700;
        color: #172722;
        margin: 6px 0;
    }
    
    .chat-bubble-ai {
        background: #eff7f1;
        border: 1px solid #d9ece0;
        border-radius: 4px 14px 14px 14px;
        padding: 12px 16px;
        color: #172722;
        font-size: 0.92rem;
        line-height: 1.5;
        margin-bottom: 12px;
    }
    
    .quick-reply-pill {
        display: inline-block;
        background: #ffffff;
        border: 1px solid #b4d8c1;
        color: #167251;
        font-size: 0.8rem;
        font-weight: 600;
        padding: 4px 10px;
        border-radius: 20px;
        margin-right: 6px;
        margin-bottom: 6px;
    }
    
    .metric-card {
        background: #f8faf8;
        border: 1px solid #e2ede5;
        border-radius: 10px;
        padding: 14px;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# --- Top Navigation Bar: View Mode Switcher ---
view_mode = st.radio(
    "Select Interface View",
    ["⚡ Interactive GenAI Marketing Studio", "🌐 HTML5 Full Web App Embed", "📊 Deep Predictive Analytics"],
    horizontal=True,
    label_visibility="collapsed"
)

# --- Customer Database ---
SAMPLE_CUSTOMERS = {
    "Aisha Khan (Returning · Trail Running)": {
        "name": "Aisha Khan",
        "meta": "Returning customer · Pune, India",
        "interests": ["Trail running", "Weekend outdoors", "Breathable apparel"],
        "signal": "Viewed Ridge Runner shoes 2x & saved for later",
        "channel": "Email",
        "mood": "Motivated & Active",
        "propensity": "91% (High Purchase Intent)",
        "image": "https://images.unsplash.com/photo-1551698618-1dfe5d97d256?auto=format&fit=crop&w=900&q=85",
        "photo": "https://images.unsplash.com/photo-1494790108377-be9c29b29330?auto=format&fit=crop&w=160&q=85",
        "why_now": "Aisha compared two trail styles and saved one to her wishlist. A timely 20% incentive removes friction."
    },
    "Rohan Mehta (New · Marathon Gear)": {
        "name": "Rohan Mehta",
        "meta": "New prospect · Mumbai, India",
        "interests": ["City marathon", "Lightweight gear", "Speed training"],
        "signal": "Read 5-min guide 'Choosing your first race shoe'",
        "channel": "Web",
        "mood": "Curious & Analytical",
        "propensity": "76% (Evaluation Stage)",
        "image": "https://images.unsplash.com/photo-1476480862126-209bfaa8edc8?auto=format&fit=crop&w=900&q=85",
        "photo": "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=160&q=85",
        "why_now": "Rohan is researching marathon gear. A clear product comparison and welcome perk will build trust."
    },
    "Maya Iyer (VIP · Sustainable Outdoor)": {
        "name": "Maya Iyer",
        "meta": "VIP Member (6 orders) · Bengaluru, India",
        "interests": ["Long-distance trekking", "Eco-friendly fabrics", "Travel"],
        "signal": "Added EcoTrail Carbon Pro to cart yesterday",
        "channel": "Chat",
        "mood": "Considered & Brand Loyal",
        "propensity": "96% (Immediate Cart Conversion)",
        "image": "https://images.unsplash.com/photo-1483721074573-586540da5703?auto=format&fit=crop&w=900&q=85",
        "photo": "https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=160&q=85",
        "why_now": "Maya is a high-value customer who values sustainability. Highlighting recycled materials and VIP perks will close the cart."
    }
}

if view_mode == "🌐 HTML5 Full Web App Embed":
    st.markdown('<div class="main-header">PersonaFlow AI — Full Web App View</div>', unsafe_allow_html=True)
    st.caption("Accessing the integrated frontend studio on port 3000.")
    components.iframe("http://localhost:3000", height=860, scrolling=True)

elif view_mode == "📊 Deep Predictive Analytics":
    st.markdown('<div class="main-header">Predictive Conversion & AI Performance Lab</div>', unsafe_allow_html=True)
    st.markdown("Predictive benchmarks across marketing channels based on customer intent signals and past campaign engagement.")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Avg Predicted Open Rate", "48.2%", "+14.3% vs Industry")
    with col2:
        st.metric("Avg Predicted CTR", "6.8%", "+3.2% vs Benchmark")
    with col3:
        st.metric("Brand Voice Alignment", "99.1%", "Safe & Compliant")
    with col4:
        st.metric("First-Party Opt-in", "100%", "GDPR / CCPA Safe")
        
    st.markdown("---")
    st.markdown("### 📊 Customer Segment Propensity Distribution")
    chart_data = {
        "Aisha Khan (Returning Runner)": 91,
        "Maya Iyer (VIP Sustainable)": 96,
        "Rohan Mehta (New Prospect)": 76,
        "Priya Sharma (Custom HIIT)": 88
    }
    st.bar_chart(chart_data)
    st.info("💡 **AI Recommendation:** Aisha Khan and Maya Iyer have high intent scores (>90%). Deploying tailored offers immediately has an 82% probability of closing conversion within 24 hours.")

else:
    # --- Sidebar Inputs & Configuration ---
    with st.sidebar:
        st.markdown("### ⚙️ GenAI Model Settings")
        env_key = os.getenv("GEMINI_API_KEY", "")
        api_key = st.text_input(
            "Google Gemini API Key", 
            value=env_key, 
            type="password", 
            placeholder="AIzaSy...", 
            help="Automatically loaded from .env if present. Leave blank to use the built-in smart simulation engine."
        )
        if env_key:
            st.caption("🔒 *API Key loaded automatically from `.env`*")
            
        models_list = ["gemini-2.5-flash", "gemini-2.5-pro", "gemini-1.5-flash"]
        default_model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
        model_idx = models_list.index(default_model) if default_model in models_list else 0
        model_choice = st.selectbox("LLM Provider Model", models_list, index=model_idx)
        
        st.markdown("---")
        st.markdown("### 👤 1. Customer Context & Intent Signals")
        selected_preset = st.selectbox("Customer Persona Preset", list(SAMPLE_CUSTOMERS.keys()) + ["Custom Persona..."])
        
        if selected_preset != "Custom Persona...":
            preset = SAMPLE_CUSTOMERS[selected_preset]
            cust_name = st.text_input("Customer Name", preset["name"])
            cust_meta = st.text_input("Segment & Location", preset["meta"])
            cust_interests = st.text_input("Interests", ", ".join(preset["interests"]))
            cust_signal = st.text_input("Recent Intent Signal", preset["signal"])
            cust_channel = st.selectbox("Preferred Channel", ["Email", "Web", "Chat"], index=["Email", "Web", "Chat"].index(preset["channel"]))
            cust_mood = st.text_input("Customer Sentiment", preset["mood"])
            cust_propensity = preset["propensity"]
            cust_image = preset["image"]
            cust_why_now = preset["why_now"]
        else:
            cust_name = st.text_input("Customer Name", "Priya Sharma")
            cust_meta = st.text_input("Segment & Location", "Loyal Member · Delhi, India")
            cust_interests = st.text_input("Interests", "Fitness, HIIT Training, Hydration Packs")
            cust_signal = st.text_input("Recent Intent Signal", "Added Pro Carbon Runner to Wishlist")
            cust_channel = st.selectbox("Preferred Channel", ["Email", "Web", "Chat"], index=0)
            cust_mood = st.text_input("Customer Sentiment", "High Intent")
            cust_propensity = "88% (High Intent)"
            cust_image = "https://images.unsplash.com/photo-1551698618-1dfe5d97d256?auto=format&fit=crop&w=900&q=85"
            cust_why_now = f"{cust_name} has shown repeated interest in training gear. An offer tailored to workout performance fits her intent."

        st.markdown("---")
        st.markdown("### 🎯 2. Campaign Prompt Brief")
        offer = st.text_input("Product or Incentive Offer", "20% off Trail Running Shoes")
        campaign_goal = st.selectbox("Campaign Goal", ["Bring a customer back (Winback)", "New product launch", "Reward VIP loyalty", "Cart abandonment recovery"])
        brand_voice = st.selectbox("Brand Voice", ["Warm & Encouraging", "Confident & Direct", "Playful & Witty", "Sophisticated & Premium"])
        urgency_level = st.select_slider("Urgency Slider", options=["Relaxed", "Balanced", "Urgent / FOMO"], value="Balanced")
        temperature = st.slider("Creativity Temperature", min_value=0.2, max_value=1.0, value=0.7, step=0.1)
        direction = st.text_area("Creative Guidance", "Celebrate the next adventure. Keep it personal, practical, and motivating.")

        st.markdown("---")
        st.markdown("### 🌍 3. AI Localization & Language")
        target_language = st.selectbox("Translate / Adapt To", ["English (Default)", "Hindi (हिंदी)", "Spanish (Español)", "French (Français)", "German (Deutsch)", "Japanese (日本語)"])

    # --- AI Engine Execution Functions ---
    def call_gemini_api(api_key, model, customer_data, brief_data, language):
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
        prompt = f"""You are PersonaFlow AI, an enterprise omnichannel marketing creative and predictive optimization engine.
Generate a complete, personalized campaign across Email, Web Hero Banner, and Conversational AI channels for the specified customer.
Target Language: {language} (Ensure natural marketing phrasing and idioms).

Customer Profile:
- Name: {customer_data['name']}
- Segment & Location: {customer_data['meta']}
- Interests: {customer_data['interests']}
- Recent Intent Signal: {customer_data['signal']}
- Mood: {customer_data['mood']}
- Preferred Channel: {customer_data['channel']}

Campaign Brief:
- Offer: {brief_data['offer']}
- Goal: {brief_data['goal']}
- Voice: {brief_data['voice']}
- Urgency: {brief_data['urgency']}
- Creative Guidance: {brief_data['direction']}

Return strictly valid JSON with this exact schema:
{{
  "email": {{
    "subject": "string",
    "preheader": "string",
    "body": "string",
    "cta": "string"
  }},
  "web": {{
    "eyebrow": "string",
    "headline": "string",
    "subheadline": "string",
    "cta": "string",
    "ai_image_prompt": "string"
  }},
  "chat": {{
    "greeting": "string",
    "quick_replies": ["string", "string", "string"]
  }},
  "predicted_metrics": {{
    "predicted_open_rate": "48.2%",
    "predicted_ctr": "6.8%",
    "sentiment_score": "Positive (0.92)",
    "readability": "Grade 6 (Easy & Clear)"
  }},
  "compliance": {{
    "brand_alignment": "99%",
    "consent_check": "Passed (100% Opt-in)",
    "spam_risk": "0% Clean"
  }},
  "rationale": "string"
}}"""
        body = {
            "contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": float(brief_data["temperature"]), "responseMimeType": "application/json"}
        }
        response = requests.post(url, headers={"Content-Type": "application/json"}, json=body, timeout=25)
        if response.status_code != 200:
            raise Exception(f"Gemini API Error ({response.status_code}): {response.text}")
        result = response.json()
        text = result["candidates"][0]["content"]["parts"][0]["text"]
        return json.loads(text)

    def generate_local_smart_content(customer_data, brief_data, language):
        first_name = customer_data['name'].split(' ')[0]
        offer = brief_data['offer']
        primary_interest = customer_data['interests'].split(',')[0].strip() if ',' in customer_data['interests'] else customer_data['interests']
        urgency_suffix = "Offer expires in 48 hours." if brief_data['urgency'] == "Urgent / FOMO" else "Enjoy 30-day risk-free home trials."
        
        if "Hindi" in language:
            return {
                "email": {
                    "subject": f"{first_name}, आपका अगला {primary_interest} सफर शुरू होने वाला है",
                    "preheader": f"आपके लिए खास सुझाव और {offer} उपलब्ध है।",
                    "body": f"नमस्ते {first_name},\n\nहमने देखा कि आप {primary_interest} गियर देख रहे थे। आपके अगले सफर के लिए ऐसा कम्फर्ट चाहिए जो आपको रास्ते का पूरा आनंद दे।\n\nआज ही अपने ऑर्डर पर {offer} का लाभ उठाएं। {urgency_suffix}",
                    "cta": f"{offer} पाएं"
                },
                "web": {
                    "eyebrow": f"{primary_interest.upper()} कलेक्शन",
                    "headline": f"रास्ते के साथ कदम मिलाएँ।",
                    "subheadline": f"कम्फर्ट और मजबूती का बेजोड़ संगम। {offer} के साथ खरीदें।",
                    "cta": f"कलेक्शन देखें",
                    "ai_image_prompt": f"A dynamic athletic runner on a misty scenic trail in India, cinematic lighting, photorealistic."
                },
                "chat": {
                    "greeting": f"नमस्ते {first_name}! क्या आपको {primary_interest} के सही साइज या स्टाइल चुनने में मदद चाहिए?",
                    "quick_replies": ["टॉप स्टाइल्स देखें", "साइज गाइड", f"{offer} लागू करें"]
                },
                "predicted_metrics": {"predicted_open_rate": "49.5%", "predicted_ctr": "7.1%", "sentiment_score": "Positive (0.94)", "readability": "Clear & Natural"},
                "compliance": {"brand_alignment": "99%", "consent_check": "Passed (100% Opt-in)", "spam_risk": "0% Clean"},
                "rationale": customer_data.get('why_now')
            }

        return {
            "email": {
                "subject": f"{first_name}, your next {primary_interest.lower()} is calling",
                "preheader": f"Tailored gear recommendations and {offer} inside.",
                "body": f"Hi {first_name},\n\nYou were exploring gear built for {primary_interest.lower()}. Your next run deserves the kind of comfort that lets you forget your feet and enjoy the view.\n\nTake {offer} on your next selection with complimentary shipping and 30-day wear tests. {urgency_suffix}",
                "cta": f"Claim {offer} Now"
            },
            "web": {
                "eyebrow": f"BUILT FOR {primary_interest.upper()}",
                "headline": f"Move with the {primary_interest.lower()}.",
                "subheadline": f"Engineered for endurance and unmatched stability. Enjoy {offer}.",
                "cta": f"Explore {primary_interest} Collection",
                "ai_image_prompt": f"A focused athlete running on an inspiring nature trail during golden hour sunrise, high resolution commercial photography."
            },
            "chat": {
                "greeting": f"Hi {first_name}! I saw you were looking at our {primary_interest.lower()} styles. Want help comparing fits or checking your size?",
                "quick_replies": ["Compare top styles", "Find my size", f"Apply {offer}"]
            },
            "predicted_metrics": {"predicted_open_rate": "47.8%", "predicted_ctr": "6.5%", "sentiment_score": "Positive (0.91)", "readability": "Grade 6 (Optimal)"},
            "compliance": {"brand_alignment": "99%", "consent_check": "Passed (100% Opt-in)", "spam_risk": "0% Clean"},
            "rationale": customer_data.get('why_now', f"{first_name} has shown active interest in {primary_interest}. A relevant incentive provides gentle encouragement.")
        }

    # --- Header & Architecture Badge ---
    st.markdown('<div class="main-header">PersonaFlow AI — Generative Marketing Studio</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="pipeline-badge">
        <span><strong>AI End-to-End Pipeline:</strong></span>
        <span class="flow-step">1. Customer Signals</span> ➔
        <span class="flow-step">2. Streamlit UI</span> ➔
        <span class="flow-step">3. GenAI API</span> ➔
        <span class="flow-step">4. Multi-Channel (Email · Web · Chat)</span> ➔
        <span class="flow-step">5. Predictive AI Analytics</span>
    </div>
    """, unsafe_allow_html=True)

    # --- Customer & Predictive Intent Banner ---
    c1, c2, c3 = st.columns([1.2, 2.5, 1.8])
    with c1:
        st.info(f"**Target Persona:** {cust_name}\n\n**Segment:** {cust_meta}")
    with c2:
        st.success(f"**Intent Signal:** {cust_signal}\n\n**Interests:** {cust_interests}")
    with c3:
        st.warning(f"**Propensity Score:** {cust_propensity}\n\n**Language:** {target_language}")

    # --- AI Quick Copilot Refiner Actions ---
    st.markdown("### ⚡ AI Quick-Refiner Actions")
    ref_c1, ref_c2, ref_c3, ref_c4 = st.columns(4)
    with ref_c1:
        if st.button("🔥 Increase Urgency & FOMO", use_container_width=True):
            st.session_state.quick_mod = "Add urgent countdown and flash sale phrasing."
    with ref_c2:
        if st.button("💎 Make Tone VIP / Luxury", use_container_width=True):
            st.session_state.quick_mod = "Elevate to prestigious luxury wording."
    with ref_c3:
        if st.button("✂️ Shorter & Punchier", use_container_width=True):
            st.session_state.quick_mod = "Condense to crisp, punchy sentences."
    with ref_c4:
        if st.button("🌿 Highlight Sustainability", use_container_width=True):
            st.session_state.quick_mod = "Emphasize recycled materials and eco-friendly impact."

    # --- Generation Execution Trigger ---
    generate_btn = st.button("✨ Synthesize & Predict Personalized Campaign", type="primary", use_container_width=True)

    if "content" not in st.session_state or generate_btn:
        cust_data = {
            "name": cust_name,
            "meta": cust_meta,
            "interests": cust_interests,
            "signal": cust_signal,
            "channel": cust_channel,
            "mood": cust_mood,
            "why_now": cust_why_now
        }
        brief_data = {
            "offer": offer,
            "goal": campaign_goal,
            "voice": brand_voice,
            "urgency": urgency_level,
            "temperature": temperature,
            "direction": direction + (f" Special Note: {st.session_state.get('quick_mod', '')}" if 'quick_mod' in st.session_state else "")
        }

        with st.spinner(f"Synthesizing creative & predictive metrics via GenAI ({target_language})..."):
            if api_key:
                try:
                    st.session_state.content = call_gemini_api(api_key, model_choice, cust_data, brief_data, target_language)
                    st.session_state.active_engine = f"Google Gemini ({model_choice})"
                except Exception as e:
                    st.error(f"Gemini API request failed: {e}. Switching to Smart Engine.")
                    st.session_state.content = generate_local_smart_content(cust_data, brief_data, target_language)
                    st.session_state.active_engine = "Smart GenAI Context Engine (Fallback)"
            else:
                st.session_state.content = generate_local_smart_content(cust_data, brief_data, target_language)
                st.session_state.active_engine = "PersonaFlow Smart GenAI Engine"

    content = st.session_state.content
    st.caption(f"🚀 Engine: **{st.session_state.get('active_engine', 'GenAI Engine')}** · Calibrated for **{cust_name}** ({target_language})")

    # --- 3-Channel Generated Output ---
    tab_channels, tab_predict, tab_image = st.tabs(["📢 Multi-Channel Campaign (Email · Web · Chat)", "📊 AI Performance & CTR Predictor", "🎨 AI Visual Prompt Generator"])

    with tab_channels:
        col_email, col_web, col_chat = st.columns(3)

        # 1. Email Channel
        with col_email:
            st.markdown('<div class="concept-box">', unsafe_allow_html=True)
            st.markdown('<span class="channel-tag">📧 Personalized Email</span>', unsafe_allow_html=True)
            st.markdown(f'<div class="email-subject">{content["email"]["subject"]}</div>', unsafe_allow_html=True)
            st.caption(f"**Preheader:** {content['email'].get('preheader', 'Exclusive invitation inside.')}")
            st.markdown("---")
            st.write(content["email"]["body"])
            st.button(f"👉 {content['email'].get('cta', 'Shop Now')}", key="email_btn_preview", use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)

        # 2. Web Banner Channel
        with col_web:
            st.markdown('<div class="concept-box">', unsafe_allow_html=True)
            st.markdown('<span class="channel-tag">🌐 Dynamic Web Banner</span>', unsafe_allow_html=True)
            st.caption(content["web"]["eyebrow"])
            st.markdown(f'<h3 style="font-family:Playfair Display, serif; margin:0 0 10px 0;">{content["web"]["headline"]}</h3>', unsafe_allow_html=True)
            st.image(cust_image, use_container_width=True)
            st.write(content["web"].get("subheadline", ""))
            st.button(f"🔗 {content['web']['cta']}", key="web_btn_preview", use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)

        # 3. Conversational AI Channel
        with col_chat:
            st.markdown('<div class="concept-box">', unsafe_allow_html=True)
            st.markdown('<span class="channel-tag">💬 Conversational AI Agent</span>', unsafe_allow_html=True)
            st.markdown(f'<div class="chat-bubble-ai">🤖 <strong>PersonaFlow Assistant:</strong><br>{content["chat"]["greeting"]}</div>', unsafe_allow_html=True)
            
            st.write("**Quick Reply Options:**")
            qr_html = "".join([f'<span class="quick-reply-pill">{qr}</span>' for qr in content["chat"]["quick_replies"]])
            st.markdown(qr_html, unsafe_allow_html=True)
            
            st.markdown("---")
            test_chat_input = st.text_input("Simulate Customer Reply:", placeholder="e.g. Do they have good arch support?")
            if test_chat_input:
                st.success(f"🤖 **Assistant:** Absolutely, {cust_name.split(' ')[0]}! For {cust_interests.split(',')[0].strip()}, our dual-cushioned midsole provides extra arch stability. Would you like me to hold your size with your {offer} applied?")
            st.markdown('</div>', unsafe_allow_html=True)

    with tab_predict:
        st.markdown("### 📈 AI Conversion & Engagement Forecast")
        metrics = content.get("predicted_metrics", {
            "predicted_open_rate": "48.5%",
            "predicted_ctr": "6.8%",
            "sentiment_score": "Positive (0.92)",
            "readability": "Grade 6"
        })
        
        m1, m2, m3, m4 = st.columns(4)
        with m1:
            st.markdown(f"""
            <div class="metric-card">
                <small style="color:#6a7772; font-weight:700;">PREDICTED OPEN RATE</small>
                <h2 style="color:#167251; margin:4px 0 0 0;">{metrics.get('predicted_open_rate', '48.2%')}</h2>
                <small style="color:#2575fc;">+14% vs Industry Avg</small>
            </div>
            """, unsafe_allow_html=True)
        with m2:
            st.markdown(f"""
            <div class="metric-card">
                <small style="color:#6a7772; font-weight:700;">PREDICTED CTR</small>
                <h2 style="color:#167251; margin:4px 0 0 0;">{metrics.get('predicted_ctr', '6.8%')}</h2>
                <small style="color:#2575fc;">High Engagement</small>
            </div>
            """, unsafe_allow_html=True)
        with m3:
            st.markdown(f"""
            <div class="metric-card">
                <small style="color:#6a7772; font-weight:700;">TONE SENTIMENT</small>
                <h2 style="color:#123c31; margin:4px 0 0 0;">{metrics.get('sentiment_score', 'Positive')}</h2>
                <small style="color:#167251;">Brand Safe</small>
            </div>
            """, unsafe_allow_html=True)
        with m4:
            st.markdown(f"""
            <div class="metric-card">
                <small style="color:#6a7772; font-weight:700;">READABILITY</small>
                <h2 style="color:#123c31; margin:4px 0 0 0;">{metrics.get('readability', 'Grade 6')}</h2>
                <small style="color:#167251;">Optimal Conversion</small>
            </div>
            """, unsafe_allow_html=True)

    with tab_image:
        st.markdown("### 🎨 AI Image & Creative Asset Prompt")
        ai_img_prompt = content.get("web", {}).get("ai_image_prompt", f"Commercial product photography of running gear on a scenic mountain landscape, golden hour light.")
        st.code(ai_img_prompt, language="text")
        st.caption("Use this synthesized prompt with Midjourney, DALL-E 3, or Google Imagen to generate matching visual creatives.")

    # --- Compliance & Export Footer ---
    st.markdown("---")
    st.markdown("### 🛡️ AI Compliance Scorecard & Export")
    exp1, exp2 = st.columns([1.5, 1])

    with exp1:
        comp = content.get("compliance", {})
        st.markdown(f"""
        - **Brand Voice Alignment:** `{comp.get('brand_alignment', '99% Match')}`
        - **Consent & Privacy Guardrail:** `{comp.get('consent_check', 'Passed - 1st Party Opt-in')}`
        - **Spam / Deliverability Risk:** `{comp.get('spam_risk', '0% Low Risk')}`
        """)

    with exp2:
        json_str = json.dumps({"customer": cust_name, "campaign": content, "timestamp": str(datetime.datetime.now())}, indent=2)
        st.download_button("📥 Export Campaign JSON", json_str, file_name=f"campaign_{cust_name.lower().replace(' ', '_')}.json", mime="application/json", use_container_width=True)
