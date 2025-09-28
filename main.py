import os
from typing import Optional
from dotenv import load_dotenv
from utils.config import SYSTEM_PROMPT
import google.generativeai as genai

# TODO: Load environment variables
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

class LLMClient:
    """Client for calling Gemini API."""
    
    def __init__(self, api_key: Optional[str] = None):
        # TODO: Initialize API key from parameter or env var GEMINI_API_KEY
        self.api_key = api_key or GEMINI_API_KEY
        # TODO: Raise ValueError if no key
        if not self.api_key:
            raise ValueError("API key is required for Gemini client.")
        genai.configure(api_key=self.api_key)
    
    def call(self, user_query: str) -> str:
        """Call the LLM with system prompt and user query and return text."""
        # TODO: Format prompt with SYSTEM_PROMPT and user_query
        prompt = SYSTEM_PROMPT.replace("{user_query}", user_query)
        # TODO: Call client.models.generate_content with model and contents
        model =  genai.GenerativeModel("gemini-2.5-flash")
        response = model.generate_content(prompt)

        if not response or not response.text:
            raise RuntimeError("No response from LLM.")
        return response.text.strip()
        


class MenuAssistant:
    """Assistant that answers restaurant-related queries using an LLM."""
    
    def __init__(self):
        # TODO: load env, initialize LLMClient, store SYSTEM_PROMPT
        self.llm_client = LLMClient()
        self.system_prompt = SYSTEM_PROMPT
    
    def answer(self, query: str) -> str:
        """Answer user question using the LLM and the prompt."""
        # TODO: call LLMClient.call and handle exceptions
        try:
            return self.llm_client.call(query)
        except Exception as e:
            return f"Error: {e}"   
    





def main():
    """Main function to demonstrate the travel advisor functionality."""
    test_queries = [
        "I want to visit Paris next week",
        "Planning a trip to Tokyo in December",
        "What's the weather like in New York?",
        "Should I go to Sydney this summer?",
        "Tell me about London's weather",
        "What's the best time to travel?",  # Non-travel query
        "How are you doing?"  # Non-travel query
    ]
    
    print("Restaurant Menu Assistant")
    print("=" * 40)
    
    assistant = MenuAssistant()
    
    for query in test_queries:
        print(f"\nQuery: {query}")
        result = assistant.answer(query)
        print(f"Response: {result}")
        print("-" * 40)


if __name__ == "__main__":
    main()
