from abc import ABC, abstractmethod


class BaseLLMProvider(ABC):
    """
    Base interface for all LLM providers.
    Every provider (Gemini, Ollama, OpenAI, etc.)
    must implement generate_sql().
    """

    @abstractmethod
    def generate_sql(self, prompt: str) -> str:
        """
        Generate SQL from the given prompt.
        """
        pass