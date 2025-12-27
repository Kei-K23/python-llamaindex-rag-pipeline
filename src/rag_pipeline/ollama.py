from llama_index.llms.ollama import Ollama

ollama = Ollama(
    model="qwen3:1.7b",
    request_timeout=120.0,
    context_window=8000,
)
