import os

from mcp import StdioServerParameters
from smolagents import CodeAgent, LiteLLMModel, ToolCollection

model = LiteLLMModel(
    model_id="ollama_chat/qwen3:8b",
    api_base="http://localhost:11434",
    num_ctx=8192,
)

server_parameters = StdioServerParameters(
    command="uvx",
    args=["--quiet", "--with", "mcp<2", "pubmedmcp@0.1.3"],  # pubmedmcp usa FastMCP de mcp 1.x; con mcp 2.x no arranca
    env={"UV_PYTHON": "3.12", **os.environ},
)

with ToolCollection.from_mcp(server_parameters, trust_remote_code=True) as tool_collection:
    agent = CodeAgent(
        tools=[*tool_collection.tools],
        model=model,
        add_base_tools=True,
        additional_authorized_imports=["json", "pandas"],
    )
    agent.run("Please find a remedy for hangover.")
