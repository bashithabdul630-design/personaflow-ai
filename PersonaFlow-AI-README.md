# PersonaFlow AI — Generative Marketing Platform

A GenAI platform that turns **one campaign brief** into a personalised **email**, a dynamic **web banner** and a conversational **AI agent script**, built on Google Gemini 2.5.

Developed during my Gen-AI internship at Object Automation System Solutions Pvt Ltd (Aug 2026 – Sep 2026).

## Features

- **3 content channels × 3 strategic variants** — 9 campaign variations from a single brief
- **Prompt-construction layer** combining 6 campaign controls (goal, brand voice, urgency, temperature, language, offer) with customer persona signals
- **Performance forecaster** for 3 results (open rate, click-through rate, sentiment match) so marketers can compare variants before sending
- **Consent guardrail** — content is generated only from consented customer signals
- **Human review** — Refine and Approve steps before anything is used
- **AI copilot** — one-click tone shifts, multi-language adaptation and an image-prompt generator

## Tech Stack

Python · JavaScript · Google Gemini 2.5 · Streamlit

## Getting Started

```bash
git clone https://github.com/YOUR-USERNAME/personaflow-ai.git
cd personaflow-ai
pip install -r requirements.txt
```

Add your Gemini API key (never commit it):

```bash
# .env
GEMINI_API_KEY=your_key_here
```

Run the app:

```bash
streamlit run app.py
```

## Screenshots

*Add screenshots of the brief form, the 9 variants and the forecaster here.*

## Testing

Tested across multiple customer personas and campaign settings; response-handling and interface bugs were fixed during testing.

## Responsible AI

Consent controls, data privacy and human-in-the-loop approval are built into the workflow.

## Author

**Abdul Basith T** — [LinkedIn](https://linkedin.com/in/abdul-bashith-222b8540a) · bashithabdul630@gmail.com
