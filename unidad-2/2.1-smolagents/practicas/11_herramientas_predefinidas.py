from smolagents import (
    DuckDuckGoSearchTool,
    FinalAnswerTool,
    LiteLLMModel,
    PythonInterpreterTool,
    ToolCallingAgent,
    UserInputTool,
    VisitWebpageTool,
    # GoogleSearchTool,  # necesita SERPER_API_KEY o SERPAPI_API_KEY: no lo usamos
)

model = LiteLLMModel(
    model_id="ollama_chat/qwen3:8b",
    api_base="http://localhost:11434",
    num_ctx=8192,
    temperature=0.5,
)

agent = ToolCallingAgent(
    tools=[
        DuckDuckGoSearchTool(),
        VisitWebpageTool(),
        PythonInterpreterTool(authorized_imports=["json", "pandas", "numpy"]),
        UserInputTool(),
        FinalAnswerTool(),
    ],
    model=model,
    max_steps=8,
)

# Ejemplo opcional del curso (descomenta solo si tienes clave):
# google_agent = ToolCallingAgent(
#     tools=[GoogleSearchTool(provider="serper")],  # lee SERPER_API_KEY del entorno
#     model=model,
# )

result = agent.run(
    "Search the web for the current population of Gotham City in the Batman comics, "
    "then use the python interpreter to calculate how many pizzas you would need "
    "if each pizza feeds 4 people. Give me the final number."
)
print(result)
