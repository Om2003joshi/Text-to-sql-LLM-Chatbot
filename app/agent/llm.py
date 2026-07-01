from app.core.config import settings

from app.agent.providers.gemini import GeminiProvider
# from app.agent.providers.ollama import OllamaProvider


def get_llm():
    """
    Return the configured LLM provider.
    """

    provider = settings.LLM_PROVIDER.lower()

    if provider == "gemini":
        return GeminiProvider()

    # elif provider == "ollama":
    #     return OllamaProvider()

    raise ValueError(
        f"Unsupported LLM provider: {provider}"
    )


def generate_sql(prompt: str) -> str:
    """
    Generate SQL using the configured LLM.
    """

    llm = get_llm()

    return llm.generate_sql(prompt)