import os
from groq import Groq

# Load from environment variables
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")

class GroqBrain:
    def __init__(self):
        self.client = Groq(api_key=GROQ_API_KEY)
        self.model = "llama-3.3-70b-versatile"

    def generate_response(self, persona, topic, history, rules=""):
        """Generates a dynamic, persona-driven rebuttal using Groq API."""
        
        # Construct the conversation context for the LLM
        context = "\n".join([f"{h[0]}: {h[1]}" for h in history])
        
        system_prompt = f"""
        You are {persona.name}, {persona.title}. 
        The debate topic is: {topic}.
        
        Mandatory Rules for this Debate:
        {rules if rules else "No specific rules set."}
        
        General Instructions:
        1. Stay in character at ALL TIMES. Use sarcasm, logic, and a strong ideological stance.
        2. Keep your response concise (max 2-3 sentences).
        3. Directly address the points made by the opponent in the history.
        4. Be fierce and intelligent. This is a high-stakes debate.
        5. Return ONLY the plain text of your statement. 
        6. DO NOT use ANY HTML tags, CSS styles, or binary/meta notation (like <font>).
        7. DO NOT use double quotes around your entire response.
        """

        try:
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": f"Current Debate History:\n{context}\n\nYour turn to respond as {persona.name}."}
                ],
                temperature=0.8,
                max_tokens=150
            )
            response = completion.choices[0].message.content.strip()
            
            # Post-process to remove any accidental HTML tags
            import re
            clean_text = re.sub(r'<[^>]*>', '', response)
            return clean_text.replace('"', '') if clean_text.startswith('"') and clean_text.endswith('"') else clean_text
            
        except Exception as e:
            return f"[API Error: {str(e)}]. I refuse to engage with such broken logic."

llm_service = GroqBrain()
