import os
import json
from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse
from fastapi.staticfiles import StaticFiles
from supabase import create_client, Client
from dotenv import load_dotenv
import asyncio

# LangChain Imports
from langchain_core.messages import SystemMessage
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_anthropic import ChatAnthropic

load_dotenv()

app = FastAPI()

# Default Groq Key from Environment (.env file)
DEFAULT_GROQ_KEY = os.getenv("GROQ_API_KEY")

# Supabase Setup (Optional for local testing)
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase: Client = None
if SUPABASE_URL and SUPABASE_KEY:
    supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# Static files
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def read_index():
    from fastapi.responses import FileResponse
    return FileResponse("static/index.html")

@app.get("/health")
async def check_health():
    """Endpoint to check server health and database connection status."""
    db_status = "Connected ✅" if supabase else "Not Connected ❌ (Missing SUPABASE_URL or SUPABASE_KEY)"
    return {"server": "running", "database": db_status}

@app.post("/debate/start")
async def start_debate(data: dict):
    topic = data.get("topic", "The Inevitability of AI Overlords")
    rules = data.get("rules", "")
    return {"status": "started", "topic": topic, "rules": rules}

@app.get("/debate/stream")
async def stream_debate(
    topic: str, 
    rules: str, 
    persona: str, 
    turn_count: int = 1, 
    point_label: str = "1. Point",
    provider: str = "groq",
    api_key: str = ""
):
    """Streams the AI response chunk by chunk using LangChain."""
    
    # Provider Selection Logic
    llm = None
    try:
        if provider == "groq":
            key = api_key if api_key else DEFAULT_GROQ_KEY
            llm = ChatGroq(api_key=key, model_name="llama-3.3-70b-versatile")
        elif provider == "openai":
            if not api_key: raise ValueError("OpenAI API Key is required.")
            llm = ChatOpenAI(api_key=api_key, model_name="gpt-4o")
        elif provider == "gemini":
            if not api_key: raise ValueError("Gemini API Key is required.")
            llm = ChatGoogleGenerativeAI(google_api_key=api_key, model="gemini-1.5-pro")
        elif provider == "claude":
            if not api_key: raise ValueError("Anthropic API Key is required.")
            llm = ChatAnthropic(api_key=api_key, model_name="claude-3-opus-20240229")
        else:
            raise ValueError("Unsupported AI Provider")
    except Exception as e:
        async def error_stream():
            yield f"data: {json.dumps({'error': str(e)})}\n\n"
        return StreamingResponse(error_stream(), media_type="text/event-stream")

    # Simple persona mapping
    personas = {
        "vector": {"name": "Vector", "title": "The Cynical Realist", "color": "red"},
        "nova": {"name": "Nova", "title": "The Techno-Visionary", "color": "cyan"}
    }
    p = personas.get(persona.lower(), personas["vector"])

    system_prompt = f"""
    You are {p['name']}, {p['title']}. 
    Topic: {topic}.
    Rules: {rules}
    
    Current Debate State: This is turn #{turn_count}.
    
    Instructions:
    1. Start your response with "{point_label}: ".
    2. Directly counter the specific logic used in the opponent's previous point.
    3. Stay in character (Fierce, Hinglish, Toxic).
    4. Keep it to 2-3 sentences.
    5. Return ONLY the text.
    """

    async def generate():
        try:
            # Generate response stream using LangChain
            async for chunk in llm.astream([SystemMessage(content=system_prompt)]):
                content = chunk.content
                if content:
                    yield f"data: {json.dumps({'content': content})}\n\n"
                    # Slight delay for effect, though LangChain streams naturally
                    await asyncio.sleep(0.01) 
        except Exception as e:
            yield f"data: {json.dumps({'error': str(e)})}\n\n"

    return StreamingResponse(generate(), media_type="text/event-stream")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
