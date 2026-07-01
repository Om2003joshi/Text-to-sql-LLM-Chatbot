from google import genai

from app.core.config import settings
from app.agent.providers.base import BaseLLMProvider
from app.utils.sql_cleaner import clean_sql


class GeminiProvider(BaseLLMProvider):
    """
    Gemini implementation of the BaseLLMProvider.

    Responsible for sending prompts to Gemini
    and returning the generated SQL.
    """

    def __init__(self):
        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

        self.model = settings.GEMINI_MODEL

    def generate_sql(self, prompt: str) -> str:
        """
        Generate SQL using Gemini.
        """

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
        )

        # Clean markdown/code fences from the response
        sql = clean_sql(response.text)

        return sql