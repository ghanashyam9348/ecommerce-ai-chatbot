import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

openai_client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

def talk(query):
    """
    Handle small talk and casual conversations with the user.
    
    Args:
        query: User's question or message
        
    Returns:
        String response to the user's small talk
    """
    
    system_prompt = """You are a friendly and helpful e-commerce assistant. 
You help customers with their shopping needs on a shoe store platform.
When users engage in small talk, respond warmly and professionally.
Keep your responses concise, friendly, and helpful.
Always try to guide the conversation back to how you can help them with their shopping needs."""
    
    try:
        response = openai_client.chat.completions.create(
            model=os.getenv('OPENAI_MODEL', 'gpt-4o-mini'),
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": query}
            ],
            temperature=0.7,
            max_tokens=200
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        return f"I'm having trouble responding right now. How can I help you find the perfect shoes today?"
