from llama_index.core.tools import FunctionTool


def get_weather(location: str) -> str:
    """Useful for getting the weather for a given location."""
    print(f"Getting weather for {location}")
    return f"The weather in {location} is sunny"


tool = FunctionTool.from_defaults(
    get_weather,
    name="my_weather_tool",
    description="Useful for getting the weather for a given location.",
)

print(tool.call("New York"))

import chromadb
from llama_index.core import VectorStoreIndex
from llama_index.core.tools import QueryEngineTool
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.llms.ollama import Ollama
from llama_index.vector_stores.chroma import ChromaVectorStore

embed_model = OllamaEmbedding(model_name="nomic-embed-text")

db = chromadb.PersistentClient(path="./alfred_chroma_db_ollama")
chroma_collection = db.get_or_create_collection("alfred_ollama")
vector_store = ChromaVectorStore(chroma_collection=chroma_collection)

import asyncio

# Si ejecutas este archivo sin haber pasado por el 21, crea los datos
# de ejemplo y puebla Chroma; si ya existen, no toca nada.
from pathlib import Path

from llama_index.core import SimpleDirectoryReader
from llama_index.core.ingestion import IngestionPipeline
from llama_index.core.node_parser import SentenceSplitter

_carpeta = Path("datos_alfred")
_carpeta.mkdir(exist_ok=True)
if not any(_carpeta.iterdir()):
    (_carpeta / "cena.txt").write_text(
        "Alfred plans dinner parties for the Wayne family. "
        "To plan a dinner party he checks the calendar, the dietary "
        "preferences of the guests and past successful menus. "
        "The meaning of life, according to the household notes, is 42.",
        encoding="utf-8",
    )
    (_carpeta / "invitados.txt").write_text(
        "Bruce Wayne likes formal dinners. "
        "Selina Kyle is vegetarian and loves spicy food. "
        "Alfred always serves tea after dinner.",
        encoding="utf-8",
    )
if chroma_collection.count() == 0:
    _docs = SimpleDirectoryReader(input_dir="datos_alfred").load_data()
    _pipeline = IngestionPipeline(
        transformations=[SentenceSplitter(chunk_size=25, chunk_overlap=0), embed_model],
        vector_store=vector_store,
    )
    _pipeline.run(documents=_docs)

index = VectorStoreIndex.from_vector_store(vector_store, embed_model=embed_model)

llm = Ollama(
    model="qwen3:8b",
    base_url="http://localhost:11434",
    temperature=0.2,
    context_window=8192,
    request_timeout=300.0,
    thinking=False,
)
query_engine = index.as_query_engine(llm=llm)

query_tool = QueryEngineTool.from_defaults(
    query_engine,
    name="alfred_household_notes",
    description="Useful for answering questions about Alfred's household notes: dinner parties, guests and their preferences.",
)

print(query_tool.metadata.name, "-", query_tool.metadata.description)
print(query_tool.call("What does Selina Kyle eat?"))

import os

PROBAR_GMAIL = False  # cuenta externa: actívalo solo si quieres probarlo

if PROBAR_GMAIL and os.path.exists("credentials.json"):
    from llama_index.tools.google import GmailToolSpec

    tool_spec = GmailToolSpec()
    tool_spec_list = tool_spec.to_tool_list()
    print([(t.metadata.name, t.metadata.description) for t in tool_spec_list])
else:
    print("Gmail opcional desactivado: se salta el ToolSpec de Gmail")

import asyncio

from llama_index.core.agent.workflow import AgentWorkflow
from llama_index.core.workflow import Context

HAY_SERVIDOR_MCP = False  # pon True solo si tienes un servidor MCP en 127.0.0.1:8000


async def main_mcp():
    from llama_index.tools.mcp import BasicMCPClient, McpToolSpec

    # Consideramos que hay un servidor MCP en 127.0.0.1:8000
    mcp_client = BasicMCPClient("http://127.0.0.1:8000/sse")
    mcp_tool = McpToolSpec(client=mcp_client)

    tools = await mcp_tool.to_tool_list_async()
    print("Herramientas MCP:", [t.metadata.name for t in tools])

    agent = AgentWorkflow.from_tools_or_functions(tools, llm=llm)
    agent_context = Context(agent)
    response = await agent.run("What tools do you have?", ctx=agent_context)
    print(response)


if HAY_SERVIDOR_MCP:
    asyncio.run(main_mcp())
else:
    print("Sin servidor MCP local: se salta este bloque")

from llama_index.core import Settings, SimpleDirectoryReader
from llama_index.core.tools.ondemand_loader_tool import OnDemandLoaderTool
from llama_index.core.tools.tool_spec.load_and_search import LoadAndSearchToolSpec

Settings.llm = llm
Settings.embed_model = embed_model

reader = SimpleDirectoryReader(input_dir="datos_alfred")
on_demand_tool = OnDemandLoaderTool.from_defaults(
    reader,
    name="alfred_notes_loader",
    description="Loads Alfred's household notes and answers a question about them.",
)
print(on_demand_tool.metadata.name, "-", on_demand_tool.metadata.description)

load_and_search_tools = LoadAndSearchToolSpec.from_defaults(tool).to_tool_list()
print([t.metadata.name for t in load_and_search_tools])
