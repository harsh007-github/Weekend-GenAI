from functools import lru_cache
from dotenv import load_dotenv
from langchain_nvidia import ChatNVIDIA

load_dotenv()


@lru_cache(maxsize=8)
def get_llm(
    model: str = "nvidia/nemotron-3-ultra-550b-a55b",
    temperature: float = 0.2,
    top_p: float = 0.95,
    max_tokens: int = 16384,
) -> ChatNVIDIA:
    return ChatNVIDIA(
        model=model,
        temperature=temperature,
        top_p=top_p,
        max_tokens=max_tokens,
    )