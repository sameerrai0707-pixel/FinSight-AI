import os
from langchain_ollama import ChatOllama
from langchain_openrouter import ChatOpenRouter


def get_llm():

    provider = os.getenv("LLM_PROVIDER", "ollama").lower()

    # Cloud deployment: OpenRouter
    if provider == "openrouter":

        api_key = os.getenv("OPENROUTER_API_KEY")

        if not api_key:
            raise ValueError("OPENROUTER_API_KEY is not configured")

        return ChatOpenRouter(
            model=os.getenv("OPENROUTER_MODEL", "openrouter/free"),
            api_key=api_key,
            temperature=0.2
        )

    # Local development: Ollama
    return ChatOllama(
        model=os.getenv("OLLAMA_MODEL", "qwen3:1.7b"),
        base_url=os.getenv(
            "OLLAMA_BASE_URL",
            "http://finsight-ollama:11434"
        ),
        temperature=0.2,
        num_ctx=8192
    )