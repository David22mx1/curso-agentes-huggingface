from smolagents import DuckDuckGoSearchTool, LiteLLMModel, ToolCallingAgent

model = LiteLLMModel(
    model_id="ollama_chat/qwen3:8b",
    api_base="http://localhost:11434",
    num_ctx=8192,
    temperature=0.5,
)

agent = ToolCallingAgent(tools=[DuckDuckGoSearchTool()], model=model)

agent.run("Search for the best music recommendations for a party at the Wayne's mansion.")
