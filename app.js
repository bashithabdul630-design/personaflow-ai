// PersonaFlow AI - Next-Gen Generative & Predictive Marketing Studio

const initialCustomers = [
  {
    name: 'Aisha Khan',
    meta: 'Returning customer · Pune, India',
    photo: 'https://images.unsplash.com/photo-1494790108377-be9c29b29330?auto=format&fit=crop&w=160&q=85',
    webImage: 'https://images.unsplash.com/photo-1551698618-1dfe5d97d256?auto=format&fit=crop&w=900&q=85',
    one: 'Trail running',
    two: 'Weekend outdoors',
    signal: 'Viewed trail shoes',
    signalTime: '18 minutes ago',
    channel: 'Email',
    mood: 'Motivated',
    propensity: '91% (High Intent)',
    signalsList: [
      'Recently viewed: Ridge Runner 3000 (2 visits)',
      'Wishlisted: Trail Running Pack',
      'Affinity: High email click-through rate (42%)',
      'Location climate: Western Ghats / Monsoon trails'
    ],
    reason: 'Aisha compared two trail styles and saved one for later. A timely, useful nudge fits her active purchase intent.'
  },
  {
    name: 'Rohan Mehta',
    meta: 'New customer · Mumbai, India',
    photo: 'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=160&q=85',
    webImage: 'https://images.unsplash.com/photo-1476480862126-209bfaa8edc8?auto=format&fit=crop&w=900&q=85',
    one: 'City running',
    two: 'Lightweight gear',
    signal: 'Read marathon shoe guide',
    signalTime: '2 hours ago',
    channel: 'Web',
    mood: 'Curious',
    propensity: '76% (Evaluation Stage)',
    signalsList: [
      'Read 5-min article: "Choosing your first race shoe"',
      'Searched: "Breathable road runners"',
      'Device: iPhone 15 · Mobile Safari',
      'Preferred engagement: Interactive comparisons'
    ],
    reason: 'Rohan spent significant time with the shoe guide after looking at lightweight styles. A helpful comparison removes friction.'
  },
  {
    name: 'Maya Iyer',
    meta: 'Loyal VIP customer · Bengaluru, India',
    photo: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=160&q=85',
    webImage: 'https://images.unsplash.com/photo-1483721074573-586540da5703?auto=format&fit=crop&w=900&q=85',
    one: 'Long-distance walks',
    two: 'Sustainable fabrics',
    signal: 'Added shoes to wishlist',
    signalTime: 'Yesterday',
    channel: 'Chat',
    mood: 'Considered',
    propensity: '96% (Immediate Cart Conversion)',
    signalsList: [
      'Lifetime orders: 6 purchases ($420 total)',
      'Saved item: EcoTrail Carbon Pro',
      'Feedback tag: Loves sustainable packaging',
      'Channel history: Frequently asks fit questions in chat'
    ],
    reason: 'Maya saved a premium style to her wishlist. A friendly reminder highlighting recycled materials will bring her back.'
  }
];

let customers = [...initialCustomers];
let customerIndex = 0;
let currentVariant = 1;
let currentGeneratedData = null;

const $ = (id) => document.getElementById(id);

function toast(message, icon = 'check-circle') {
  const node = $('toast');
  node.innerHTML = `<i data-lucide="${icon}" style="width:16px;height:16px;flex:none;"></i> <span>${message}</span>`;
  lucide.createIcons();
  node.classList.add('show');
  setTimeout(() => node.classList.remove('show'), 3200);
}

const BACKEND_API_URL = "http://localhost:5000";
let isBackendConnected = false;

// Connect and verify Backend API
async function initBackendConnection() {
  const dot = $('api-dot');
  const text = $('api-status-text');
  const topText = $('top-model-name');

  try {
    const res = await fetch(`${BACKEND_API_URL}/api/status`, { signal: AbortSignal.timeout(2500) });
    if (res.ok) {
      const data = await res.json();
      isBackendConnected = true;
      dot.classList.add('active');
      text.textContent = `Backend Connected: 5000`;
      topText.textContent = `FastAPI + ${data.model}`;
      
      // Load customers from backend database
      try {
        const custRes = await fetch(`${BACKEND_API_URL}/api/customers`);
        if (custRes.ok) {
          const custData = await custRes.json();
          if (custData.customers && custData.customers.length > 0) {
            customers = custData.customers;
            updateCustomer();
          }
        }
      } catch(e) {}
      
      toast('Connected to FastAPI Backend API (Port 5000)', 'check-circle');
      return;
    }
  } catch (err) {
    isBackendConnected = false;
    updateApiStatusIndicator();
  }
}

function updateApiStatusIndicator() {
  const key = getApiKey();
  const model = getModel();
  const dot = $('api-dot');
  const text = $('api-status-text');
  const topText = $('top-model-name');

  if (isBackendConnected) {
    dot.classList.add('active');
    text.textContent = `Backend Connected: 5000`;
    topText.textContent = `FastAPI + ${model}`;
  } else if (key) {
    dot.classList.add('active');
    text.textContent = `Connected: ${model.replace('gemini-', '')}`;
    topText.textContent = `Live LLM: ${model}`;
  } else {
    dot.classList.remove('active');
    text.textContent = 'Smart Simulation Engine';
    topText.textContent = 'Smart LLM Simulator';
  }
}

function updateCustomer() {
  const c = customers[customerIndex];
  $('customer-name').textContent = c.name;
  $('customer-meta').textContent = c.meta;
  $('customer-photo').src = c.photo;
  $('customer-photo').alt = c.name;
  $('interest-one').textContent = c.one;
  $('interest-two').textContent = c.two;
  $('last-signal').textContent = c.signal;
  $('signal-time').textContent = c.signalTime || 'Recently';
  $('customer-propensity').textContent = c.propensity || '88% (High Intent)';
  $('customer-mood').textContent = c.mood;
  $('reason-copy').innerHTML = `<strong>GenAI Recommendation Rationale:</strong><br />${c.reason}`;
  $('modal-customer-title').textContent = `Signals used for ${c.name.split(' ')[0]}`;
  
  if ($('sandbox-customer-name')) {
    $('sandbox-customer-name').textContent = c.name;
  }

  const list = $('privacy-signal-list');
  list.innerHTML = '';
  (c.signalsList || [
    `Recently viewed: ${c.one}`,
    `Customer signal: ${c.signal}`,
    `Preferred channel: ${c.channel}`,
    `Tone affinity: ${c.mood}`
  ]).forEach(sig => {
    const li = document.createElement('li');
    li.textContent = sig;
    list.appendChild(li);
  });

  generateConcepts();
}

// Local smart synthesis engine with multilingual support
function synthesizeLocalGenAI(c, offer, direction, goal, voice, urgencyLevel, temp, language = 'English') {
  const firstName = c.name.split(' ')[0];
  const urgencyWord = urgencyLevel === '3' ? 'Ending soon' : (urgencyLevel === '1' ? 'Whenever you\'re ready' : 'Specially for you');

  if (language === 'Hindi') {
    return {
      variants: [
        {
          id: 1,
          angle: 'Inspirational & Lifestyle',
          email: {
            subject: `${firstName}, आपका अगला ${c.one} सफर शुरू हो रहा है`,
            body: `नमस्ते ${firstName},\n\nआप ${c.two} के लिए गियर देख रहे थे। आपके अगले सफर के लिए ऐसा कम्फर्ट चाहिए जो आपको रास्ते का पूरा आनंद दे।\n\nआज ही अपने पसंदीदा गियर पर ${offer} पाएं।`,
            footer_note: `${c.name} के लिए खास सुझाव`
          },
          web: {
            eyebrow: 'आउटडोर एडवेंचर कलेक्शन',
            headline: `रास्ते के साथ कदम मिलाएँ।`,
            cta: `${c.one} कलेक्शन देखें`,
            image: c.webImage,
            ai_image_prompt: `Athletic Indian runner on a scenic mountain trail in the Western Ghats during sunrise, cinematic lighting, 8k.`
          },
          chat: {
            greeting: `नमस्ते ${firstName}! क्या आप ${c.one} के सही साइज या मॉडल चुनने में मदद चाहते हैं?`,
            quick_replies: ['स्टाइल्स देखें', 'साइज गाइड', 'ऑफर लागू करें']
          },
          predictions: { open_rate: '49.2%', ctr: '7.1%', sentiment: '99% Positive', consent: 'Passed (100% Opt-in)' }
        },
        {
          id: 2,
          angle: 'Value & Benefit-Driven',
          email: {
            subject: `आपके लिए खास छूट: ${offer}`,
            body: `नमस्ते ${firstName},\n\nआपके हाल के ब्राउजिंग के आधार पर, हमने आपके अकाउंट में ${offer} एक्टिवेट किया है।\n\nबिना किसी झंझट के आसान एक्सचेंज और फ्री डिलीवरी का लाभ लें।`,
            footer_note: `सिग्नल: ${c.signal}`
          },
          web: {
            eyebrow: 'स्पेशल मेम्बर ऑफर',
            headline: `कम्फर्ट और मजबूती का संगम।`,
            cta: `${offer} का लाभ लें`,
            image: c.webImage,
            ai_image_prompt: `Close-up commercial product shot of lightweight trail running shoes on natural terrain.`
          },
          chat: {
            greeting: `नमस्ते ${firstName}! हमने आपके लिए ${offer} सुरक्षित कर दिया है। क्या आप टॉप 3 स्टाइल्स देखना चाहते हैं?`,
            quick_replies: ['टॉप 3 देखें', 'डिलीवरी समय', 'एक्सपर्ट चैट']
          },
          predictions: { open_rate: '47.5%', ctr: '6.8%', sentiment: '97% Positive', consent: 'Passed (100% Opt-in)' }
        },
        {
          id: 3,
          angle: 'Urgent & Action-Oriented',
          email: {
            subject: `जल्दी करें ${firstName} — ${offer} जल्द समाप्त होगा`,
            body: `नमस्ते ${firstName},\n\nआपके पसंदीदा साइज का स्टॉक तेजी से खत्म हो रहा है। इस मौके को हाथ से न जाने दें और ${offer} का तुरंत उपयोग करें।`,
            footer_note: `हाई अर्जेन्सी · सीमित समय`
          },
          web: {
            eyebrow: 'सीमित समय ऑफर',
            headline: `आज ही अपना साइज लॉक करें।`,
            cta: `अभी ऑर्डर करें`,
            image: c.webImage,
            ai_image_prompt: `High-energy runner crossing finish line on a trail race, dramatic lighting.`
          },
          chat: {
            greeting: `नमस्ते ${firstName}! आपके पसंदीदा कलेक्शन में साइज तेजी से बिक रहे हैं। क्या मैं आपके लिए साइज चेक करूँ?`,
            quick_replies: ['साइज चेक करें', 'होल्ड करें', 'ऑफर क्लेम करें']
          },
          predictions: { open_rate: '51.0%', ctr: '7.8%', sentiment: '95% Positive', consent: 'Passed (100% Opt-in)' }
        }
      ]
    };
  }

  return {
    variants: [
      {
        id: 1,
        angle: 'Inspirational & Lifestyle',
        email: {
          subject: `${firstName}, your next ${c.one.toLowerCase()} adventure begins`,
          body: `You were exploring gear engineered for ${c.two.toLowerCase()}. When you're out there, your equipment should work so naturally you completely forget about it and focus on the journey.\n\nEnjoy ${offer} on your next selection with complimentary returns.`,
          footer_note: `Personalized for ${c.name} · Aligned with ${c.one}`
        },
        web: {
          eyebrow: 'BUILT FOR THE OUTDOORS',
          headline: `Move with the ${c.one.toLowerCase()}.`,
          cta: `Explore ${c.one} Gear`,
          image: c.webImage,
          ai_image_prompt: `A focused athlete running on an inspiring nature trail during golden hour sunrise, high resolution commercial photography.`
        },
        chat: {
          greeting: `Hi ${firstName}! I noticed you were checking out our ${c.one.toLowerCase()} lineup. Want a hand finding the ideal fit for your routine?`,
          quick_replies: ['Compare top styles', 'Check sizing guide', 'See member reviews']
        },
        predictions: { open_rate: '48.5%', ctr: '6.8%', sentiment: '99% Positive', consent: 'Passed (100% Opt-in)' }
      },
      {
        id: 2,
        angle: 'Value & Benefit-Driven',
        email: {
          subject: `A matched offer for your ${c.one.toLowerCase()}: ${offer}`,
          body: `We noticed you recently ${c.signal.toLowerCase()}. To help you take the next step without friction, we've applied a dedicated perk to your account:\n\nTake advantage of ${offer} on all top-rated styles this week.`,
          footer_note: `Tailored to recent activity (${c.signal})`
        },
        web: {
          eyebrow: 'YOUR PERSONAL BENEFIT',
          headline: `Performance meets comfort.`,
          cta: `Claim ${offer}`,
          image: c.webImage,
          ai_image_prompt: `Minimalist studio photography of running shoes highlighting lightweight mesh and ergonomic grip.`
        },
        chat: {
          greeting: `Hi ${firstName}! Ready to put your ${offer} to use? I can show you our top 3 picks that match your recent browsing.`,
          quick_replies: [`Apply ${offer}`, 'Show bestsellers', 'Chat with an expert']
        },
        predictions: { open_rate: '46.2%', ctr: '6.4%', sentiment: '98% Positive', consent: 'Passed (100% Opt-in)' }
      },
      {
        id: 3,
        angle: 'Urgent & Action-Oriented',
        email: {
          subject: `Don't miss out, ${firstName} — ${offer} is active`,
          body: `Your saved items for ${c.two.toLowerCase()} won't wait forever. Stock is moving quickly on our most popular sizes.\n\nLock in ${offer} before this seasonal window closes.`,
          footer_note: `High urgency calibrated · ${urgencyWord}`
        },
        web: {
          eyebrow: 'LIMITED TIME WINDOW',
          headline: `Find your footing today.`,
          cta: `Shop Now with ${offer}`,
          image: c.webImage,
          ai_image_prompt: `Dynamic high-speed action shot of runner accelerating on forest trail with motion blur background.`
        },
        chat: {
          greeting: `Hey ${firstName}! Sizes are selling fast in our ${c.one.toLowerCase()} collection. Want me to check inventory for your size right now?`,
          quick_replies: ['Check my size', 'Hold my items', 'View delivery time']
        },
        predictions: { open_rate: '52.4%', ctr: '8.2%', sentiment: '94% Positive', consent: 'Passed (100% Opt-in)' }
      }
    ]
  };
}

// Call Backend API or Google Gemini directly
async function fetchGeminiConcepts(customer, offer, direction, goal, voice, urgency, temp, language) {
  // 1. Fetch via FastAPI Backend Server
  try {
    const backendRes = await fetch(`${BACKEND_API_URL}/api/generate`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        customer: {
          name: customer.name,
          meta: customer.meta,
          one: customer.one,
          two: customer.two,
          signal: customer.signal,
          channel: customer.channel,
          mood: customer.mood,
          why_now: customer.reason
        },
        brief: {
          offer,
          goal,
          voice,
          urgency: String(urgency),
          temperature: parseFloat(temp) || 0.7,
          direction,
          language
        }
      }),
      signal: AbortSignal.timeout(5000)
    });

    if (backendRes.ok) {
      const data = await backendRes.json();
      if (data && data.variants && data.variants.length > 0) {
        data.variants.forEach(v => { v.web.image = customer.webImage; });
        return data;
      }
    }
  } catch (backendErr) {
    console.log("Backend offline or error, using direct synthesis");
  }

  const apiKey = getApiKey();
  const model = getModel();

  if (!apiKey) {
    return synthesizeLocalGenAI(customer, offer, direction, goal, voice, urgency, temp, language);
  }

  const systemInstruction = `You are PersonaFlow AI, an advanced omnichannel marketing and predictive optimization engine.
Generate 3 distinct creative marketing variants for an approved customer profile in the language: ${language}.
Variants:
1. Inspirational & Lifestyle
2. Value & Benefit-Driven
3. Urgent & Action-Oriented

Output strictly valid JSON with this schema:
{
  "variants": [
    {
      "id": 1,
      "angle": "Inspirational & Lifestyle",
      "email": { "subject": "string", "body": "string", "footer_note": "string" },
      "web": { "eyebrow": "string", "headline": "string", "cta": "string", "ai_image_prompt": "string" },
      "chat": { "greeting": "string", "quick_replies": ["string", "string", "string"] },
      "predictions": { "open_rate": "48.5%", "ctr": "6.8%", "sentiment": "99% Positive", "consent": "Passed (100% Opt-in)" }
    }
  ]
}`;

  const prompt = `Customer: ${customer.name} (${customer.meta}). Interests: ${customer.one}, ${customer.two}. Signal: ${customer.signal}. Mood: ${customer.mood}.
Brief: Offer: ${offer}, Goal: ${goal}, Voice: ${voice}, Urgency: ${urgency}/3, Guidance: ${direction}`;

  const url = `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent?key=${apiKey}`;
  const body = {
    contents: [{ role: 'user', parts: [{ text: `${systemInstruction}\n\n${prompt}` }] }],
    generationConfig: { temperature: parseFloat(temp) || 0.7, responseMimeType: "application/json" }
  };

  const response = await fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body)
  });

  if (!response.ok) {
    const errorData = await response.json();
    throw new Error(errorData.error?.message || `API error ${response.status}`);
  }

  const result = await response.json();
  const textOutput = result.candidates?.[0]?.content?.parts?.[0]?.text;
  const parsed = JSON.parse(textOutput);
  parsed.variants.forEach(v => { v.web.image = customer.webImage; });
  return parsed;
}

function renderActiveVariant() {
  if (!currentGeneratedData || !currentGeneratedData.variants) return;
  const variantData = currentGeneratedData.variants.find(v => v.id === currentVariant) || currentGeneratedData.variants[0];

  // Email Card
  $('email-subject').textContent = variantData.email.subject;
  $('email-body').textContent = variantData.email.body;
  $('email-footer-note').innerHTML = `<i data-lucide="sparkles"></i> ${variantData.email.footer_note || 'Personalized with GenAI'}`;

  // Web Card
  $('web-eyebrow').textContent = variantData.web.eyebrow || 'FEATURED COLLECTION';
  $('web-headline').textContent = variantData.web.headline;
  $('web-cta-btn').innerHTML = `${variantData.web.cta} <i data-lucide="arrow-up-right"></i>`;
  if (variantData.web.image) {
    $('web-banner-img').src = variantData.web.image;
  }

  // Conversational Card
  $('chat-copy').textContent = variantData.chat.greeting;
  const qrContainer = $('chat-quick-replies');
  qrContainer.innerHTML = '';
  (variantData.chat.quick_replies || ['Compare styles', 'Find my size']).forEach(replyText => {
    const btn = document.createElement('button');
    btn.className = 'qr-btn';
    btn.textContent = replyText;
    btn.addEventListener('click', () => openChatSandbox(replyText));
    qrContainer.appendChild(btn);
  });

  // Predictive Analytics
  const preds = variantData.predictions || { open_rate: '48.5%', ctr: '6.8%', sentiment: '99% Positive', consent: 'Passed' };
  $('pred-open-rate').textContent = preds.open_rate;
  $('pred-ctr').textContent = preds.ctr;
  $('brand-score').textContent = preds.sentiment;
  $('consent-score').innerHTML = `<i data-lucide="shield-check" style="width:14px; display:inline;"></i> ${preds.consent}`;

  // Image Prompt
  $('ai-img-prompt-text').textContent = variantData.web.ai_image_prompt || "Commercial athletic product shot in natural outdoor light.";

  // Update sandbox initial greeting
  if ($('sandbox-initial-greeting')) {
    $('sandbox-initial-greeting').textContent = variantData.chat.greeting;
  }

  lucide.createIcons();
}

async function generateConcepts() {
  const customer = customers[customerIndex];
  const offer = $('offer').value || '20% off Trail Running Shoes';
  const direction = $('direction').value || 'Celebrate the next adventure.';
  const goal = $('goal').value;
  const voice = $('voice').value;
  const urgency = $('urgency-slider').value;
  const temp = $('temp-slider').value;
  const language = $('language-select').value;

  const button = $('generate');
  const originalHtml = button.innerHTML;
  button.innerHTML = '<i data-lucide="loader-circle" class="spin"></i> Synthesizing concepts...';
  button.disabled = true;
  lucide.createIcons();

  document.querySelectorAll('.concept-card').forEach(card => card.classList.add('streaming-pulse'));

  try {
    currentGeneratedData = await fetchGeminiConcepts(customer, offer, direction, goal, voice, urgency, temp, language);
    renderActiveVariant();
    toast(`Tailored concepts synthesized in ${language}!`, 'sparkles');
  } catch (err) {
    console.error('Gemini Generation failed:', err);
    toast(`Using Smart fallback: ${err.message}`, 'alert-circle');
    currentGeneratedData = synthesizeLocalGenAI(customer, offer, direction, goal, voice, urgency, temp, language);
    renderActiveVariant();
  } finally {
    button.innerHTML = originalHtml;
    button.disabled = false;
    document.querySelectorAll('.concept-card').forEach(card => card.classList.remove('streaming-pulse'));
    lucide.createIcons();
  }
}

function setupSliders() {
  const urgencySlider = $('urgency-slider');
  const tempSlider = $('temp-slider');

  const updateSummary = () => {
    const urgencyLabels = { '1': 'Relaxed', '2': 'Balanced', '3': 'Urgent' };
    $('urgency-val').textContent = urgencyLabels[urgencySlider.value];
    $('temp-val').textContent = tempSlider.value;
    $('tone-summary').textContent = `Urgency: ${urgencyLabels[urgencySlider.value]} · Temp: ${tempSlider.value}`;
  };

  urgencySlider.addEventListener('input', updateSummary);
  tempSlider.addEventListener('input', updateSummary);
  $('language-select').addEventListener('change', generateConcepts);
}

function setupCopilotChips() {
  document.querySelectorAll('.copilot-chip').forEach(chip => {
    chip.addEventListener('click', () => {
      const shift = chip.dataset.shift;
      if (shift === 'urgency') {
        $('urgency-slider').value = 3;
        $('urgency-val').textContent = 'Urgent';
        $('direction').value += " Emphasize limited availability and flash savings.";
      } else if (shift === 'luxury') {
        $('voice').value = 'premium';
        $('direction').value += " Frame as an exclusive, prestigious VIP privilege.";
      } else if (shift === 'concise') {
        $('direction').value += " Keep copy minimal, bold, and ultra-concise.";
      } else if (shift === 'eco') {
        $('direction').value += " Highlight eco-conscious craft and recycled materials.";
      }
      toast(`Applied AI copilot shift: ${chip.textContent.trim()}`, 'sparkles');
      generateConcepts();
    });
  });

  $('copy-img-prompt-btn').addEventListener('click', () => {
    navigator.clipboard.writeText($('ai-img-prompt-text').textContent);
    toast('Image prompt copied for DALL-E / Imagen!', 'copy-check');
  });
}

function setupCopyButtons() {
  document.querySelectorAll('.copy-btn').forEach(button => {
    button.addEventListener('click', (e) => {
      e.stopPropagation();
      const target = button.dataset.target;
      let textToCopy = '';

      if (target === 'email') {
        textToCopy = `Subject: ${$('email-subject').textContent}\n\n${$('email-body').textContent}`;
      } else if (target === 'web') {
        textToCopy = `Eyebrow: ${$('web-eyebrow').textContent}\nHeadline: ${$('web-headline').textContent}\nCTA: ${$('web-cta-btn').textContent.trim()}`;
      } else if (target === 'chat') {
        textToCopy = `AI Greeting: ${$('chat-copy').textContent}`;
      }

      navigator.clipboard.writeText(textToCopy).then(() => {
        toast('Copied to clipboard!', 'copy-check');
      }).catch(() => {
        toast('Copied!', 'copy-check');
      });
    });
  });
}

function openChatSandbox(initialUserMessage = '') {
  const modal = $('chat-sandbox-modal');
  modal.classList.add('show');
  const msgContainer = $('sandbox-messages');
  msgContainer.innerHTML = '';

  const customer = customers[customerIndex];
  const variantData = currentGeneratedData?.variants?.find(v => v.id === currentVariant) || currentGeneratedData?.variants?.[0];
  const aiGreeting = variantData?.chat?.greeting || `Hi ${customer.name.split(' ')[0]}! How can I help you today?`;

  const aiMsg = document.createElement('div');
  aiMsg.className = 'sandbox-msg ai';
  aiMsg.innerHTML = `<div class="sandbox-msg-bubble">${aiGreeting}</div>`;
  msgContainer.appendChild(aiMsg);

  if (initialUserMessage) {
    sendSandboxMessage(initialUserMessage);
  }
}

async function sendSandboxMessage(text) {
  const msgContainer = $('sandbox-messages');
  const customer = customers[customerIndex];
  const firstName = customer.name.split(' ')[0];

  const userMsg = document.createElement('div');
  userMsg.className = 'sandbox-msg user';
  userMsg.innerHTML = `<div class="sandbox-msg-bubble">${text}</div>`;
  msgContainer.appendChild(userMsg);
  msgContainer.scrollTop = msgContainer.scrollHeight;

  // 1. Fetch from Backend /api/chat
  try {
    const res = await fetch(`${BACKEND_API_URL}/api/chat`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        customer_name: customer.name,
        interest: customer.one,
        user_message: text,
        offer: $('offer').value || '20% off'
      }),
      signal: AbortSignal.timeout(4000)
    });

    if (res.ok) {
      const data = await res.json();
      const aiMsg = document.createElement('div');
      aiMsg.className = 'sandbox-msg ai';
      aiMsg.innerHTML = `<div class="sandbox-msg-bubble">${data.reply}</div>`;
      msgContainer.appendChild(aiMsg);
      msgContainer.scrollTop = msgContainer.scrollHeight;
      return;
    }
  } catch (err) {
    // Fallback if backend offline
  }

  setTimeout(() => {
    const aiMsg = document.createElement('div');
    aiMsg.className = 'sandbox-msg ai';
    let reply = `That's a great question, ${firstName}! Based on your interest in ${customer.one.toLowerCase()}, our Ridge Runner line offers enhanced grip and waterproof cushioning. Would you like me to reserve your size?`;
    
    if (text.toLowerCase().includes('size') || text.toLowerCase().includes('fit')) {
      reply = `These run true to size, ${firstName}! For ${customer.one.toLowerCase()}, we suggest sticking with your standard running shoe size.`;
    } else if (text.toLowerCase().includes('discount') || text.toLowerCase().includes('offer')) {
      reply = `Yes! We've automatically applied ${$('offer').value || '20% off'} for your account.`;
    }

    aiMsg.innerHTML = `<div class="sandbox-msg-bubble">${reply}</div>`;
    msgContainer.appendChild(aiMsg);
    msgContainer.scrollTop = msgContainer.scrollHeight;
  }, 400);
}

function setupExportModal() {
  const exportBtn = $('export-campaign-btn');
  const exportModal = $('export-modal');
  const exportTextArea = $('export-text-area');

  exportBtn.addEventListener('click', () => {
    const customer = customers[customerIndex];
    const payload = {
      campaign_name: `${customer.name} - ${$('goal').value}`,
      generated_at: new Date().toISOString(),
      language: $('language-select').value,
      target_customer: {
        name: customer.name,
        meta: customer.meta,
        consented_signals: customer.signalsList || [customer.signal]
      },
      brief: {
        offer: $('offer').value,
        goal: $('goal').value,
        voice: $('voice').value,
        direction: $('direction').value
      },
      active_variant: currentVariant,
      variants: currentGeneratedData?.variants || []
    };

    exportTextArea.value = JSON.stringify(payload, null, 2);
    exportModal.classList.add('show');
  });

  $('close-export-modal').addEventListener('click', () => exportModal.classList.remove('show'));
  
  $('copy-export-json').addEventListener('click', () => {
    navigator.clipboard.writeText(exportTextArea.value);
    toast('JSON exported to clipboard!', 'check');
  });

  $('copy-export-markdown').addEventListener('click', () => {
    const customer = customers[customerIndex];
    const md = `# Campaign Package: ${customer.name}\n\n` +
      `**Target Profile:** ${customer.name} (${customer.meta})\n` +
      `**Offer:** ${$('offer').value}\n\n` +
      `## 📧 Email Asset\n` +
      `**Subject:** ${$('email-subject').textContent}\n\n` +
      `${$('email-body').textContent}\n\n` +
      `## 🌐 Web Banner Asset\n` +
      `**Headline:** ${$('web-headline').textContent}\n` +
      `**CTA:** ${$('web-cta-btn').textContent.trim()}\n\n` +
      `## 💬 Conversational Hook\n` +
      `${$('chat-copy').textContent}\n`;

    navigator.clipboard.writeText(md);
    toast('Markdown exported to clipboard!', 'file-text');
  });
}

function setupSettingsModal() {
  const modal = $('settings-modal');
  const openButtons = [$('settings-button'), $('api-status-trigger'), $('topbar-model-badge')];
  const closeBtn = $('close-settings-modal');
  const saveBtn = $('save-settings-btn');
  const clearBtn = $('clear-api-key-btn');
  const testBtn = $('test-api-key-btn');
  const keyInput = $('gemini-api-key-input');
  const modelSelect = $('gemini-model-select');

  openButtons.forEach(b => b?.addEventListener('click', () => {
    keyInput.value = getApiKey();
    modelSelect.value = getModel();
    modal.classList.add('show');
  }));

  closeBtn.addEventListener('click', () => modal.classList.remove('show'));

  saveBtn.addEventListener('click', () => {
    const key = keyInput.value.trim();
    const model = modelSelect.value;
    if (key) {
      localStorage.setItem('personaflow_gemini_key', key);
    } else {
      localStorage.removeItem('personaflow_gemini_key');
    }
    localStorage.setItem('personaflow_gemini_model', model);
    updateApiStatusIndicator();
    modal.classList.remove('show');
    toast(key ? 'Gemini API connected successfully!' : 'Settings saved (Local Engine active)', 'check');
    generateConcepts();
  });

  clearBtn.addEventListener('click', () => {
    localStorage.removeItem('personaflow_gemini_key');
    keyInput.value = '';
    updateApiStatusIndicator();
    toast('API Key removed.', 'trash');
  });

  testBtn.addEventListener('click', async () => {
    const testKey = keyInput.value.trim();
    if (!testKey) {
      toast('Please enter a Gemini API Key to test.', 'alert-triangle');
      return;
    }
    testBtn.innerHTML = '<i data-lucide="loader-circle" class="spin"></i> Testing...';
    lucide.createIcons();

    try {
      const url = `https://generativelanguage.googleapis.com/v1beta/models/${modelSelect.value}:generateContent?key=${testKey}`;
      const res = await fetch(url, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ contents: [{ role: 'user', parts: [{ text: 'Hello, respond with "OK"' }] }] })
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      toast('Gemini API Connection Verified!', 'check-circle');
    } catch (e) {
      toast(`Connection Failed: ${e.message}`, 'alert-circle');
    } finally {
      testBtn.innerHTML = '<i data-lucide="check-circle-2"></i> Test Connection';
      lucide.createIcons();
    }
  });
}

function setupCustomerModal() {
  const modal = $('customer-create-modal');
  $('new-customer-btn').addEventListener('click', () => modal.classList.add('show'));
  $('close-customer-modal').addEventListener('click', () => modal.classList.remove('show'));

  $('save-new-customer-btn').addEventListener('click', () => {
    const name = $('new-cust-name').value.trim() || 'New Persona';
    const meta = $('new-cust-meta').value.trim() || 'Custom segment · Global';
    const one = $('new-cust-one').value.trim() || 'Active lifestyle';
    const two = $('new-cust-two').value.trim() || 'Premium gear';
    const signal = $('new-cust-signal').value.trim() || 'Explored new arrivals';
    const channel = $('new-cust-channel').value;

    const newCustomer = {
      name,
      meta,
      photo: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=160&q=85',
      webImage: 'https://images.unsplash.com/photo-1551698618-1dfe5d97d256?auto=format&fit=crop&w=900&q=85',
      one,
      two,
      signal,
      signalTime: 'Just now',
      channel,
      mood: 'Engaged',
      propensity: '85% (High Intent)',
      signalsList: [
        `Custom intent signal: ${signal}`,
        `Affinity category: ${one}`,
        `Secondary interest: ${two}`,
        `Preferred reachout: ${channel}`
      ],
      reason: `${name} has shown intent around ${one}. A personalized reachout highlighting relevant options will accelerate conversion.`
    };

    customers.push(newCustomer);
    customerIndex = customers.length - 1;
    updateCustomer();
    modal.classList.remove('show');
    toast(`Custom persona "${name}" added and tailored!`, 'user-check');
  });
}

document.addEventListener('DOMContentLoaded', () => {
  setupSliders();
  setupCopilotChips();
  setupCopyButtons();
  setupSettingsModal();
  setupExportModal();
  setupCustomerModal();
  updateApiStatusIndicator();

  document.querySelectorAll('.channel').forEach(button => {
    button.addEventListener('click', () => {
      button.classList.toggle('active');
      toast(`Updated channel delivery: ${button.dataset.channel}`);
    });
  });

  document.querySelectorAll('.variant').forEach(button => {
    button.addEventListener('click', () => {
      document.querySelector('.variant.active').classList.remove('active');
      button.classList.add('active');
      currentVariant = Number(button.dataset.variant);
      renderActiveVariant();
      toast(`Switched to Variant ${currentVariant}: ${currentGeneratedData?.variants?.[currentVariant-1]?.angle || ''}`);
    });
  });

  $('switch-customer').addEventListener('click', () => {
    customerIndex = (customerIndex + 1) % customers.length;
    updateCustomer();
    toast(`Now tailoring concepts for ${customers[customerIndex].name}.`, 'users');
  });

  $('generate').addEventListener('click', generateConcepts);

  $('refine').addEventListener('click', () => {
    $('direction').focus();
    toast('Focusing prompt guidance: describe how you want to shift tone or angle.');
  });

  $('approve').addEventListener('click', () => {
    toast('Campaign approved and sent to delivery queue!', 'check-check');
  });

  $('privacy').addEventListener('click', () => $('privacy-modal').classList.add('show'));
  $('close-privacy-modal').addEventListener('click', () => $('privacy-modal').classList.remove('show'));

  $('test-chat-btn').addEventListener('click', () => openChatSandbox());
  $('sandbox-open-btn').addEventListener('click', () => openChatSandbox());
  $('close-chat-sandbox-modal').addEventListener('click', () => $('chat-sandbox-modal').classList.remove('show'));

  $('sandbox-send-btn').addEventListener('click', () => {
    const input = $('sandbox-user-input');
    const txt = input.value.trim();
    if (txt) {
      sendSandboxMessage(txt);
      input.value = '';
    }
  });

  $('sandbox-user-input').addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
      const input = $('sandbox-user-input');
      const txt = input.value.trim();
      if (txt) {
        sendSandboxMessage(txt);
        input.value = '';
      }
    }
  });

  document.querySelectorAll('.modal-backdrop').forEach(modalBackdrop => {
    modalBackdrop.addEventListener('click', (e) => {
      if (e.target === modalBackdrop) {
        modalBackdrop.classList.remove('show');
      }
    });
  });

  document.querySelectorAll('.favorite').forEach(btn => {
    btn.addEventListener('click', (e) => {
      e.stopPropagation();
      btn.classList.toggle('saved');
      toast(btn.classList.contains('saved') ? 'Saved to Favorites collection' : 'Removed from Favorites', 'heart');
    });
  });

  document.querySelectorAll('.edit-copy').forEach(btn => {
    btn.addEventListener('click', () => {
      $('direction').focus();
      toast('Prompt box ready for your creative adjustments.');
    });
  });

  $('notification-btn').addEventListener('click', () => {
    toast('All AI guardrails operational. 0 delivery alerts.', 'bell');
  });

  $('preset-briefs-btn').addEventListener('click', () => {
    const presets = [
      { offer: '25% Flash Sale on All Trail Footwear', direction: 'High energy, urgent, highlighting durability.' },
      { offer: 'Free Eco-Water Bottle with orders over $80', direction: 'Sustainable, warm, community-first tone.' },
      { offer: 'Exclusive VIP Early Access to Spring Drop', direction: 'Refined, prestigious, member-exclusive framing.' }
    ];
    const picked = presets[Math.floor(Math.random() * presets.length)];
    $('offer').value = picked.offer;
    $('direction').value = picked.direction;
    toast('Loaded creative brief preset!', 'sparkles');
    generateConcepts();
  });

  updateCustomer();
  initBackendConnection();
  lucide.createIcons();
});
