import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables from .env file
load_dotenv()


class GPT4oMiniClient:
    """Client for interacting with OpenAI's GPT-4o-mini model."""

    def __init__(self):
        """Initialize the OpenAI client with API key from environment variables."""
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError(
                "OPENAI_API_KEY environment variable not set. "
                "Please set it in your .env file or system environment."
            )
        self.client = OpenAI(api_key=api_key)
        self.model = "gpt-4o-mini"

    def generate_response(self, prompt: str, max_tokens: int = 500) -> str:
        """
        Generate a response from GPT-4o-mini.

        Args:
            prompt: The prompt to send to the model
            max_tokens: Maximum tokens in the response (default: 500)

        Returns:
            The generated response text
        """
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=max_tokens,
            )
            return response.choices[0].message.content
        except Exception as e:
            raise RuntimeError(f"Error generating response from OpenAI: {str(e)}")

    def chat(self, messages: list, max_tokens: int = 500) -> str:
        """
        Send a chat conversation to GPT-4o-mini.

        Args:
            messages: List of message dictionaries with 'role' and 'content'
            max_tokens: Maximum tokens in the response (default: 500)

        Returns:
            The generated response text
        """
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=max_tokens,
            )
            return response.choices[0].message.content
        except Exception as e:
            raise RuntimeError(f"Error in chat with OpenAI: {str(e)}")


if __name__ == "__main__":
    # Example usage
    client = GPT4oMiniClient()
    response = client.generate_response("What is the capital of France?")
    print(f"Response: {response}")

