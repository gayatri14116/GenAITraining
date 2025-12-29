
import os
import requests
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class GroqClient:
    """Client for interacting with Groq API."""

    def __init__(self):
        """Initialize the Groq client with API key from environment variables."""
        api_key = os.getenv("GROQ_API_KEY")
        api_url = "https://api.groq.com/openai/v1"
        if not api_key:
            raise ValueError(
                "GROQ_API_KEY environment variable not set. "
                "Please set it in your .env file or system environment."
            )
        self.api_key = api_key
        self.api_url = api_url
        # Initialize your actual Groq client here if available

    def generate_response(self, prompt: str, max_tokens: int = 500) -> str:
        """
        Generate a response from Groq API.

        Args:
            prompt: The prompt to send to the model
            max_tokens: Maximum tokens in the response (default: 500)

        Returns:
            The generated response text
        """
        try:
            url = self.api_url.rstrip("/") + "/chat/completions"
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            data = {
                "model": "llama-3.1-8b-instant",
                "messages": [
                    {"role": "user", "content": prompt}
                ],
                "temperature":0.2,
                "max_tokens": max_tokens
            }
            resp = requests.post(url, headers=headers, json=data, timeout=30)
            try:
                resp.raise_for_status()
            except Exception as e:
                raise RuntimeError(f"Groq API error: {resp.status_code} {resp.text}")
            result = resp.json()
            return result["choices"][0]["message"]["content"]
        except Exception as e:
            raise RuntimeError(f"Error generating response from Groq: {str(e)}")

    def chat(self, messages: list, max_tokens: int = 500) -> dict:
        """
        Send a chat conversation to Groq API.

        Args:
            messages: List of message dictionaries with 'role' and 'content'
            max_tokens: Maximum tokens in the response (default: 500)

        Returns:
            A dict with answer (summary, intent, priority), confidence_score, and suggested_actions
        """
        try:
            # Add a system prompt to instruct the LLM to reply in structured JSON
            system_prompt = (
                "You are a support assistant. For every user query, respond ONLY in the following JSON format: "
                '{"answer": {"summary": "<short summary>", "intent": "<intent>", "priority": "high|medium|low"}, "confidence_score": <float>, "suggested_actions": [<action1>, <action2>, ...]}'
                "\nDo not include any text outside the JSON object."
            )
            if not messages or messages[0].get("role") != "system":
                messages = [{"role": "system", "content": system_prompt}] + messages
            url = self.api_url.rstrip("/") + "/chat/completions"
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            data = {
                "model": "llama-3.1-8b-instant",
                "messages": messages,
                "max_tokens": max_tokens
            }
            resp = requests.post(url, headers=headers, json=data, timeout=30)
            try:
                resp.raise_for_status()
            except Exception as e:
                raise RuntimeError(f"Groq API error: {resp.status_code} {resp.text}")
            result = resp.json()
            content = result["choices"][0]["message"]["content"]
            import json
            try:
                response = json.loads(content)
            except Exception as ex:
                response = {
                    "answer": {
                        "summary": f"Could not parse summary. Raw response: {content}",
                        "intent": "unknown",
                        "priority": "low"
                    },
                    "confidence_score": 0.0,
                    "suggested_actions": [f"Check response format. Error: {str(ex)}"],
                    "raw_response": content
                }
            return response
        except Exception as e:
            raise RuntimeError(f"Error in chat with Groq: {str(e)}")

if __name__ == "__main__":
    # Example usage
    client = GroqClient()
    response = client.generate_response("What is the capital of France?")
    print(f"Response: {response}")
