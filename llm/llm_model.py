import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

MODEL_NAME = "gpt-4o-mini"

class LLMGrammarDetector:
    def __init__(self):
        print(f"Initializing OpenAI API with {MODEL_NAME}...")
        
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError(
                "OpenAI API key not found!\n"
                "Please create a .env file with: OPENAI_API_KEY=your-key-here"
            )
        
        self.client = OpenAI(api_key=api_key)
        self.model = MODEL_NAME
        
        print("✓ OpenAI client initialized")

    def generate(self, prompt, max_tokens=100):
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a grammar expert that detects errors in sentences."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=max_tokens,
                temperature=0
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"⚠ API error: {e}")
            return "Error: No"
