from llama_index.llms.ollama import Ollama

llm = Ollama(
    model="qwen3:8b",
    base_url="http://localhost:11434",
    temperature=0.7,
    context_window=8192,
    request_timeout=300.0,
    thinking=False,
    additional_kwargs={"num_predict": 100},
)

response = llm.complete("Hello, how are you?")
print(response)
# I am good, how can I help you today? (o algo parecido)
