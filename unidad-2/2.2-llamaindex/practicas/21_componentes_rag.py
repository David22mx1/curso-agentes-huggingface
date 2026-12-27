import asyncio
from pathlib import Path

from llama_index.core import SimpleDirectoryReader
from llama_index.core.ingestion import IngestionPipeline
from llama_index.core.node_parser import SentenceSplitter
from llama_index.embeddings.ollama import OllamaEmbedding

# Creamos datos de ejemplo (en el curso la carpeta ya existiría)
carpeta = Path("datos_alfred")
carpeta.mkdir(exist_ok=True)
(carpeta / "cena.txt").write_text(
    "Alfred plans dinner parties for the Wayne family. "
    "To plan a dinner party he checks the calendar, the dietary "
    "preferences of the guests and past successful menus. "
    "The meaning of life, according to the household notes, is 42.",
    encoding="utf-8",
)
(carpeta / "invitados.txt").write_text(
    "Bruce Wayne likes formal dinners. "
    "Selina Kyle is vegetarian and loves spicy food. "
    "Alfred always serves tea after dinner.",
    encoding="utf-8",
)

reader = SimpleDirectoryReader(input_dir="datos_alfred")
documents = reader.load_data()
print(f"Documentos cargados: {len(documents)}")

embed_model = OllamaEmbedding(model_name="nomic-embed-text")

pipeline = IngestionPipeline(
    transformations=[
        SentenceSplitter(chunk_overlap=0),
        embed_model,
    ]
)

nodes = pipeline.run(documents=documents)
print(f"Nodos creados: {len(nodes)}")
print(nodes[0].get_content())

import chromadb
from llama_index.vector_stores.chroma import ChromaVectorStore

db = chromadb.PersistentClient(path="./alfred_chroma_db_ollama")
chroma_collection = db.get_or_create_collection("alfred_ollama")
vector_store = ChromaVectorStore(chroma_collection=chroma_collection)

pipeline = IngestionPipeline(
    transformations=[
        SentenceSplitter(chunk_size=25, chunk_overlap=0),
        embed_model,
    ],
    vector_store=vector_store,
)

if chroma_collection.count() == 0:
    pipeline.run(documents=documents)
print(f"Nodos guardados en Chroma: {chroma_collection.count()}")

from llama_index.core import VectorStoreIndex
from llama_index.llms.ollama import Ollama

index = VectorStoreIndex.from_vector_store(vector_store, embed_model=embed_model)

llm = Ollama(
    model="qwen3:8b",
    base_url="http://localhost:11434",
    temperature=0.2,
    context_window=8192,
    request_timeout=300.0,
    thinking=False,
)

# Solo recuperar, sin generar respuesta
retriever = index.as_retriever(similarity_top_k=3)
for nodo in retriever.retrieve("What is the meaning of life?"):
    print(round(nodo.score, 3), nodo.get_content()[:80])

query_engine = index.as_query_engine(
    llm=llm,
    response_mode="tree_summarize",
)

response = query_engine.query("What is the meaning of life?")
print(response)
# The meaning of life is 42

from llama_index.core.evaluation import FaithfulnessEvaluator

evaluator = FaithfulnessEvaluator(llm=llm)

response = query_engine.query(
    "What does Alfred check to plan a dinner party?"
)
print(response)

eval_result = evaluator.evaluate_response(response=response)
print("¿Respuesta fiel al contexto?", eval_result.passing)
print(eval_result.feedback)

import os

os.environ["LANGFUSE_PUBLIC_KEY"] = "pk-lf-..."
os.environ["LANGFUSE_SECRET_KEY"] = "sk-lf-..."
os.environ["LANGFUSE_HOST"] = "https://cloud.langfuse.com"  # EU region

if "..." not in os.environ["LANGFUSE_PUBLIC_KEY"]:
    from langfuse import get_client

    langfuse = get_client()
    print("Langfuse listo:", langfuse.auth_check())
else:
    print("Langfuse opcional: bloque saltado (claves sin rellenar).")
