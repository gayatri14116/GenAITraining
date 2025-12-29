from google.generativeai import GenerativeAI
from openai import OpenAI
class OpenAIClient:
    def __init__(self, api_key: str | None = None):
        if not api_key:
            raise ValueError("API key cannot be blank or None")
        self.api_key = api_key
        try:
            self.client = OpenAI(base_url="https://api.openai.com/v1",
            api_key=self.api_key)
        except Exception as e:
            raise
        

    def generate_response(self, prompt):
        response = self.client.completions.create(model="text-davinci-003", prompt=prompt)
        return response.choices[0].text.strip()
