import httpx
import ollama

from config import OLLAMA_URL


class OllamaService:

    @staticmethod
    def is_running():
        try:
            response = httpx.get(OLLAMA_URL, timeout=5)
            return response.text == "Ollama is running"
        except httpx.HTTPError:
            return False

    @staticmethod
    def get_models():
        if not OllamaService.is_running():
            return []

        models = ollama.list().models

        return [model.model for model in models]