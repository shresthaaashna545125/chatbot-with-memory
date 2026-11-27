from openai import OpenAI

class LLMmodel:
    def __init__(self, model_name="local"):
        self.model_name = model_name
        self.client = OpenAI( base_url="http://127.0.0.1:8000", api_key="None", timeout=30, max_retries=3 )
    def generate_response(self, messages, max_tokens=5000):
        stream_response = self.client.chat.completions.create(
                    model =self.model_name,
                    messages=messages,
                    stream=True,
                    reasoning_effort="low", 
                    max_tokens=max_tokens)
        for chunk in stream_response:
            content = chunk.choices[0].delta.content
            if content:
                yield content
