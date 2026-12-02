import os
import json
import datetime
from typing import List, Optional, Dict, Any
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import requests
from dotenv import load_dotenv

# Load .env file
load_dotenv()

app = FastAPI(
    title="PersonaFlow AI Backend",
    description="Full-Stack Generative Marketing API Server",
    version="1.0.0"
)

# Enable CORS for frontend clients
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Data Models ---
class CustomerModel(BaseModel):
    name: str
    meta: str
    one: Optional[str] = "Trail running"
    two: Optional[str] = "Outdoor adventure"
    signal: str
    channel: str = "Email"
    mood: Optional[str] = "Motivated"
    why_now: Optional[str] = None
    signalsList: Optional[List[str]] = None

class BriefModel(BaseModel):
    offer: str
    goal: str = "winback"
    voice: str = "encouraging"
    urgency: str = "2"
    temperature: float = 0.7
    direction: str = "Celebrate the next adventure."
    language: str = "English"

class GenerateRequest(BaseModel):
    customer: CustomerModel
    brief: BriefModel

class ChatRequest(BaseModel):
    customer_name: str
    interest: str
    user_message: str
    offer: Optional[str] = "20% off"

# --- Customer Database ---
CUSTOMERS_DB = [
  {
    "id": 1,
    "name": "Aisha Khan",
    "meta": "Returning customer · Pune, India",
    "photo": "https://images.unsplash.com/photo-1494790108377-be9c29b29330?auto=format&fit=crop&w=160&q=85",
    "webImage": "https://images.unsplash.com/photo-1551698618-1dfe5d97d256?auto=format&fit=crop&w=900&q=85",
    "one": "Trail running",
    "two": "Weekend outdoors",
    "signal": "Viewed trail shoes",
    "signalTime": "18 minutes ago",
    "channel": "Email",
    "mood": "Motivated",
    "propensity": "91% (High Intent)",
    "signalsList": [
      "Recently viewed: Ridge Runner 3000 (2 visits)",
      "Wishlisted: Trail Running Pack",
      "Affinity: High email click-through rate (42%)",
      "Location climate: Western Ghats / Monsoon trails"
    ],
    "reason": "Aisha compared two trail styles and saved one for later. A timely, useful nudge fits her active purchase intent."
  },
  {
    "id": 2,
    "name": "Rohan Mehta",
    "meta": "New customer · Mumbai, India",
    "photo": "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=160&q=85",
    "webImage": "https://images.unsplash.com/photo-1476480862126-209bfaa8edc8?auto=format&fit=crop&w=900&q=85",
    "one": "City running",
    "two": "Lightweight gear",
    "signal": "Read marathon shoe guide",
    "signalTime": "2 hours ago",
    "channel": "Web",
    "mood": "Curious",
    "propensity": "76% (Evaluation Stage)",
    "signalsList": [
      "Read 5-min article: 'Choosing your first race shoe'",
      "Searched: 'Breathable road runners'",
      "Device: iPhone 15 · Mobile Safari",
      "Preferred engagement: Interactive comparisons"
    ],
    "reason": "Rohan spent significant time with the shoe guide after looking at lightweight styles. A helpful comparison removes friction."
  },
  {
    "id": 3,
    "name": "Maya Iyer",
    "meta": "Loyal VIP customer · Bengaluru, India",
    "photo": "https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=160&q=85",
    "webImage": "https://images.unsplash.com/photo-1483721074573-586540da5703?auto=format&fit=crop&w=900&q=85",
    "one": "Long-distance walks",
    "two": "Sustainable fabrics",
    "signal": "Added shoes to wishlist",
    "signalTime": "Yesterday",
    "channel": "Chat",
    "mood": "Considered",
    "propensity": "96% (Immediate Cart Conversion)",
    "signalsList": [
      "Lifetime orders: 6 purchases ($420 total)",
      "Saved item: EcoTrail Carbon Pro",
      "Feedback tag: Loves sustainable packaging",
      "Channel history: Frequently asks fit questions in chat"
    ],
    "reason": "Maya saved a premium style to her wishlist. A friendly reminder highlighting recycled materials will bring her back."
  }
]

# --- Fallback Smart GenAI Engine ---
def synthesize_smart_variants(c: CustomerModel, b: BriefModel) -> Dict[str, Any]:
    first_name = c.name.split(" ")[0]
    one = c.one or "running"
    two = c.two or "outdoors"

    if "Hindi" in b.language:
        return {
            "variants": [
                {
                    "id": 1,
                    "angle": "Inspirational & Lifestyle",
                    "email": {
                        "subject": f"{first_name}, आपका अगला {one} सफर शुरू हो रहा है",
                        "body": f"नमस्ते {first_name},\n\nआप {two} के लिए गियर देख रहे थे। आपके अगले सफर के लिए ऐसा कम्फर्ट चाहिए जो आपको रास्ते का पूरा आनंद दे।\n\nआज ही अपने पसंदीदा गियर पर {b.offer} पाएं।",
                        "footer_note": f"{c.name} के लिए खास सुझाव"
                    },
                    "web": {
                        "eyebrow": "आउटडोर एडवेंचर कलेक्शन",
                        "headline": "रास्ते के साथ कदम मिलाएँ।",
                        "cta": f"{one} कलेक्शन देखें",
                        "ai_image_prompt": "Athletic runner on a scenic mountain trail in India during sunrise, cinematic lighting, 8k."
                    },
                    "chat": {
                        "greeting": f"नमस्ते {first_name}! क्या आप {one} के सही साइज या मॉडल चुनने में मदद चाहते हैं?",
                        "quick_replies": ["स्टाइल्स देखें", "साइज गाइड", f"{b.offer} लागू करें"]
                    },
                    "predictions": {"open_rate": "49.5%", "ctr": "7.1%", "sentiment": "99% Positive", "consent": "Passed (100% Opt-in)"}
                }
            ]
        }

    return {
        "variants": [
            {
                "id": 1,
                "angle": "Inspirational & Lifestyle",
                "email": {
                    "subject": f"{first_name}, your next {one.lower()} adventure begins",
                    "body": f"You were exploring gear engineered for {two.lower()}. When you're out there, your equipment should work so naturally you completely forget about it and focus on the journey.\n\nEnjoy {b.offer} on your next selection with complimentary returns.",
                    "footer_note": f"Personalized for {c.name} · Aligned with {one}"
                },
                "web": {
                    "eyebrow": "BUILT FOR THE OUTDOORS",
                    "headline": f"Move with the {one.lower()}.",
                    "cta": f"Explore {one} Gear",
                    "ai_image_prompt": "A focused athlete running on an inspiring nature trail during golden hour sunrise, high resolution commercial photography."
                },
                "chat": {
                    "greeting": f"Hi {first_name}! I noticed you were checking out our {one.lower()} lineup. Want a hand finding the ideal fit for your routine?",
                    "quick_replies": ["Compare top styles", "Check sizing guide", "See member reviews"]
                },
                "predictions": {"open_rate": "48.5%", "ctr": "6.8%", "sentiment": "99% Positive", "consent": "Passed (100% Opt-in)"}
            },
            {
                "id": 2,
                "angle": "Value & Benefit-Driven",
                "email": {
                    "subject": f"A matched offer for your {one.lower()}: {b.offer}",
                    "body": f"We noticed you recently {c.signal.lower()}. To help you take the next step without friction, we've applied a dedicated perk to your account:\n\nTake advantage of {b.offer} on all top-rated styles this week.",
                    "footer_note": f"Tailored to recent activity ({c.signal})"
                },
                "web": {
                    "eyebrow": "YOUR PERSONAL BENEFIT",
                    "headline": "Performance meets comfort.",
                    "cta": f"Claim {b.offer}",
                    "ai_image_prompt": "Minimalist studio photography of running shoes highlighting lightweight mesh and ergonomic grip."
                },
                "chat": {
                    "greeting": f"Hi {first_name}! Ready to put your {b.offer} to use? I can show you our top 3 picks that match your recent browsing.",
                    "quick_replies": [f"Apply {b.offer}", "Show bestsellers", "Chat with an expert"]
                },
                "predictions": {"open_rate": "46.2%", "ctr": "6.4%", "sentiment": "98% Positive", "consent": "Passed (100% Opt-in)"}
            },
            {
                "id": 3,
                "angle": "Urgent & Action-Oriented",
                "email": {
                    "subject": f"Don't miss out, {first_name} — {b.offer} is active",
                    "body": f"Your saved items for {two.lower()} won't wait forever. Stock is moving quickly on our most popular sizes.\n\nLock in {b.offer} before this seasonal window closes.",
                    "footer_note": "High urgency calibrated"
                },
                "web": {
                    "eyebrow": "LIMITED TIME WINDOW",
                    "headline": "Find your footing today.",
                    "cta": f"Shop Now with {b.offer}",
                    "ai_image_prompt": "Dynamic high-speed action shot of runner accelerating on forest trail with motion blur background."
                },
                "chat": {
                    "greeting": f"Hey {first_name}! Sizes are selling fast in our {one.lower()} collection. Want me to check inventory for your size right now?",
                    "quick_replies": ["Check my size", "Hold my items", "View delivery time"]
                },
                "predictions": {"open_rate": "52.4%", "ctr": "8.2%", "sentiment": "94% Positive", "consent": "Passed (100% Opt-in)"}
            }
        ]
    }

# --- Backend REST Routes ---

@app.get("/api/health")
@app.get("/api/status")
def get_backend_status():
    api_key = os.getenv("GEMINI_API_KEY", "")
    model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    return {
        "status": "connected",
        "backend": "FastAPI",
        "port": 5000,
        "model": model,
        "api_key_configured": bool(api_key),
        "timestamp": datetime.datetime.now().isoformat()
    }

@app.get("/api/customers")
def list_customers():
    return {"status": "success", "customers": CUSTOMERS_DB}

@app.post("/api/customers")
def create_customer(c: CustomerModel):
    new_entry = c.dict()
    new_entry["id"] = len(CUSTOMERS_DB) + 1
    new_entry["photo"] = "https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=160&q=85"
    new_entry["webImage"] = "https://images.unsplash.com/photo-1551698618-1dfe5d97d256?auto=format&fit=crop&w=900&q=85"
    new_entry["propensity"] = "88% (High Intent)"
    CUSTOMERS_DB.append(new_entry)
    return {"status": "success", "customer": new_entry}

@app.post("/api/generate")
def generate_campaign(req: GenerateRequest):
    api_key = os.getenv("GEMINI_API_KEY", "")
    model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

    if not api_key:
        return synthesize_smart_variants(req.customer, req.brief)

    try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
        prompt = f"""You are PersonaFlow AI, an omnichannel marketing creative engine.
Generate 3 tailored creative variants in {req.brief.language} for:
Customer: {req.customer.name} ({req.customer.meta}), Interests: {req.customer.one}, Signal: {req.customer.signal}, Mood: {req.customer.mood}.
Brief: Offer: {req.brief.offer}, Goal: {req.brief.goal}, Voice: {req.brief.voice}, Urgency: {req.brief.urgency}/3, Guidance: {req.brief.direction}.

Output strictly valid JSON:
{{
  "variants": [
    {{
      "id": 1,
      "angle": "Inspirational & Lifestyle",
      "email": {{ "subject": "string", "body": "string", "footer_note": "string" }},
      "web": {{ "eyebrow": "string", "headline": "string", "cta": "string", "ai_image_prompt": "string" }},
      "chat": {{ "greeting": "string", "quick_replies": ["string", "string", "string"] }},
      "predictions": {{ "open_rate": "48.5%", "ctr": "6.8%", "sentiment": "99% Positive", "consent": "Passed (100% Opt-in)" }}
    }}
  ]
}}"""
        body = {
            "contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": float(req.brief.temperature), "responseMimeType": "application/json"}
        }
        res = requests.post(url, headers={"Content-Type": "application/json"}, json=body, timeout=25)
        if res.status_code != 200:
            return synthesize_smart_variants(req.customer, req.brief)
        
        parsed = json.loads(res.json()["candidates"][0]["content"]["parts"][0]["text"])
        return parsed
    except Exception:
        return synthesize_smart_variants(req.customer, req.brief)

@app.post("/api/chat")
def simulate_chat(req: ChatRequest):
    firstName = req.customer_name.split(" ")[0]
    msg = req.user_message.lower()

    if "size" in msg or "fit" in msg:
        reply = f"These run true to size, {firstName}! For {req.interest}, we suggest sticking with your standard running shoe size."
    elif "discount" in msg or "offer" in msg or "coupon" in msg:
        reply = f"Yes! We've automatically activated {req.offer} for your account. It will apply at checkout."
    else:
        reply = f"Great question, {firstName}! Based on your interest in {req.interest}, our Ridge Runner line offers enhanced grip and waterproof cushioning. Would you like to reserve your size with {req.offer} applied?"

    return {
        "status": "success",
        "customer": req.customer_name,
        "reply": reply,
        "timestamp": datetime.datetime.now().isoformat()
    }

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("BACKEND_PORT", 5000))
    print(f"[*] PersonaFlow Backend API running on http://localhost:{port}")
    uvicorn.run("server:app", host="0.0.0.0", port=port, reload=True)
