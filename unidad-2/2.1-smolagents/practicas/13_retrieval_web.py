from smolagents import CodeAgent, DuckDuckGoSearchTool, LiteLLMModel

model = LiteLLMModel(
    model_id="ollama_chat/qwen3:8b",
    api_base="http://localhost:11434",
    num_ctx=8192,
    temperature=0.5,
)

search_tool = DuckDuckGoSearchTool()

agent = CodeAgent(
    model=model,
    tools=[search_tool],
    max_steps=6,
    additional_authorized_imports=["json"],
)

response = agent.run(
    "Search for luxury superhero-themed party ideas, including decorations, "
    "entertainment, and catering."
)
print(response)
