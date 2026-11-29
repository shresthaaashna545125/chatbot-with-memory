
from openai import OpenAI


class LocalEmbedding:
    def __init__(
        self,
        model_name="local-embedding",
        base_url="http://127.0.0.1:9931/v1"
    ):
        self.model_name = model_name

        self.client = OpenAI(
            base_url=base_url,
            api_key="local"
        )

    def embed(self, texts: list[str]) -> list[list[float]]:
        response = self.client.embeddings.create(
            model=self.model_name,
            input=texts
        )

        return [
            item.embedding
            for item in response.data
        ]

    def embed_one(self, text: str) -> list[float]:
        return self.embed([text])[0]
