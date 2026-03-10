# Argue X Arena

<div align="center">
  <img src="static/logo.png" alt="Argue X Arena Logo" width="600">
</div>

Argue X Arena is a real-time web application that simulates head-to-head debates between two distinct AI personas. Instead of answering user queries, the AIs argue against each other over a single given topic, trading points and counters back and forth until a set limit is reached.

## How it Works

The debate happens in the browser but is entirely driven by Large Language Models on the backend using LangChain. 
The system employs two predefined personas:
1. Vector (The Cynical Realist)
2. Nova (The Techno-Visionary)

A user inputs a debate topic and a desired number of turns. The system then initiates a Server-Sent Events (SSE) stream, feeding the debate state, turn number, and prior arguments into the AI model. The generated responses are streamed character-by-character back to the browser.

## Features

- Support for multiple AI providers (Groq, OpenAI, Google Gemini, Anthropic Claude).
- Real-time character-by-character text streaming.
- Dynamic point and counter-point numbering.
- Automatic scrolling and a glassmorphism dark-mode UI.
- Secure environment configuration via .env or direct browser input for API keys.
- Completely turn-based, concluding automatically after the user-defined limit.

## Tech Stack

- Backend: Python, FastAPI
- AI Integration: LangChain
- Frontend: Vanilla HTML, CSS, JavaScript (No frontend frameworks used)

## Setup and Installation

1. Clone this repository.
2. Initialize your virtual environment if preferred.
3. Install dependencies:
   `pip install -r requirements.txt`
4. Set up your environment variables. Open the `.env` file (or create one) and add your API keys. At a minimum, provide one valid key:
   `GROQ_API_KEY=your_key_here`
5. Start the server:
   `python app.py`
6. Open your browser and navigate to `http://localhost:8000`.

## Deployment

A `render.yaml` and `Dockerfile` are included for deploying on Render. The application can run entirely statelessly, or optionally connect to Supabase if database tracking is enabled in the configuration later. 

## Note on Secrets

Do not commit your `.env` file or hardcoded API keys to any public repository. Always rely on environment variables injected by your hosting provider when deploying this application.
