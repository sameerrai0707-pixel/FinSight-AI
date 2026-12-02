
import os
from langchain_ollama import ChatOllama


def get_llm():

    return ChatOllama(
        model=os.getenv("OLLAMA_MODEL", "qwen3:1.7b"),
        base_url=os.getenv(
            "OLLAMA_BASE_URL",
            "http://finsight-ollama:11434"
        ),
        temperature=0.2,
        num_ctx=8192
    )
