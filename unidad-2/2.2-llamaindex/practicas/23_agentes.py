import asyncio

# Un solo event loop para todo el archivo: el cliente async de Ollama
# queda atado al primer loop y un segundo asyncio.run() falla.
runner = asyncio.Runner()

from llama_index.core.agent.workflow import AgentWorkflow
from llama_index.core.tools import FunctionTool
from llama_index.llms.ollama import Ollama


# define sample Tool -- type annotations, function names, and docstrings, are all included in parsed schemas!
def multiply(a: int, b: int) -> int:
    """Multiplies two integers and returns the resulting integer"""
    return a * b


# initialize llm
llm = Ollama(
    model="qwen3:8b",
    base_url="http://localhost:11434",
    temperature=0.2,
    context_window=8192,
    request_timeout=300.0,
    thinking=False,
)

# initialize agent
agent = AgentWorkflow.from_tools_or_functions(
    [FunctionTool.from_defaults(multiply)],
    llm=llm,
)

from llama_index.core.workflow import Context


async def main_agente():
    # stateless
    response = await agent.run("What is 2 times 2?")
    print(response)

    # remembering state
    ctx = Context(agent)
    response = await agent.run("My name is Bob.", ctx=ctx)
    print(response)
    response = await agent.run("What was my name again?", ctx=ctx)
    print(response)


runner.run(main_agente())

import chromadb
from llama_index.core import VectorStoreIndex
from llama_index.core.tools import QueryEngineTool
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.vector_stores.chroma import ChromaVectorStore

embed_model = OllamaEmbedding(model_name="nomic-embed-text")
db = chromadb.PersistentClient(path="./alfred_chroma_db_ollama")
chroma_collection = db.get_or_create_collection("alfred_ollama")
vector_store = ChromaVectorStore(chroma_collection=chroma_collection)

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

query_engine = index.as_query_engine(llm=llm, similarity_top_k=3)
query_engine_tool = QueryEngineTool.from_defaults(
    query_engine=query_engine,
    name="alfred_household_notes",
    description="Useful for answering questions about Alfred's household notes: dinner parties, guests and their preferences.",
    return_direct=False,
)

query_engine_agent = AgentWorkflow.from_tools_or_functions(
    [query_engine_tool],
    llm=llm,
    system_prompt="You are a helpful assistant that has access to a database containing persona descriptions. ",
)


async def main_rag():
    response = await query_engine_agent.run(
        "What does Alfred check to plan a dinner party?"
    )
    print(response)


runner.run(main_rag())

from llama_index.core.agent.workflow import FunctionAgent, ReActAgent
from llama_index.llms.ollama import Ollama

# Apartado duro: mismo qwen3:8b (el 14b tardaba minutos por paso en tu GPU)
llm_multi = Ollama(
    model="qwen3:8b",
    base_url="http://localhost:11434",
    temperature=0.2,
    context_window=8192,
    request_timeout=600.0,
    thinking=False,
)


# Define some tools
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


def subtract(a: int, b: int) -> int:
    """Subtract two numbers."""
    return a - b


# Create agent configs
# NOTE: we can use FunctionAgent or ReActAgent here.
# FunctionAgent works for LLMs with a function calling API.
# ReActAgent works for any LLM.
calculator_agent = ReActAgent(
    name="calculator",
    description="Performs basic arithmetic operations",
    system_prompt="You are a calculator assistant. Use your tools for any math operation.",
    tools=[add, subtract],
    llm=llm_multi,
)

query_agent = ReActAgent(
    name="info_lookup",
    description="Looks up information about XYZ",
    system_prompt="Use your tool to query a RAG system to answer information about XYZ",
    tools=[query_engine_tool],
    llm=llm_multi,
)

# Create and run the workflow
multi_agent = AgentWorkflow(
    agents=[calculator_agent, query_agent],
    root_agent="calculator",
    timeout=600,
)


async def main_multi():
    response = await multi_agent.run(user_msg="Can you add 5 and 3?")
    print(response)


runner.run(main_multi())
runner.close()
