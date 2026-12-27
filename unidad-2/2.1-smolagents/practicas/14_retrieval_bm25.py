from langchain_community.retrievers import BM25Retriever
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from smolagents import CodeAgent, DuckDuckGoSearchTool, LiteLLMModel, Tool

model = LiteLLMModel(
    model_id="ollama_chat/qwen3:8b",
    api_base="http://localhost:11434",
    num_ctx=8192,
    temperature=0.5,
)


class PartyPlanningRetrieverTool(Tool):
    name = "party_planning_retriever"
    description = (
        "Uses BM25 lexical search to retrieve relevant party planning ideas "
        "for Alfred's superhero-themed party at Wayne Manor."
    )
    inputs = {
        "query": {
            "type": "string",
            "description": (
                "The query to perform. This should be a query related to "
                "party planning or superhero themes."
            ),
        }
    }
    output_type = "string"

    def __init__(self, docs, **kwargs):
        super().__init__(**kwargs)
        self.retriever = BM25Retriever.from_documents(
            docs, k=5  # Retrieve the top 5 documents
        )

    def forward(self, query: str) -> str:
        docs = self.retriever.invoke(query)
        return "\nRetrieved ideas:\n" + "".join(
            [
                f"\n\n===== Idea {i} =====\n{doc.page_content}"
                for i, doc in enumerate(docs)
            ]
        )


# Simulate a knowledge base about party planning
party_ideas = [
    {
        "text": "A superhero-themed masquerade ball with luxury decor, including gold accents and velvet curtains.",
        "source": "Party Ideas 1",
    },
    {
        "text": "Hire a professional DJ who can play themed music for superheroes like Batman and Wonder Woman.",
        "source": "Party Ideas 2",
    },
    {
        "text": "For catering, serve dishes named after superheroes, like 'The Hulk's Green Smoothie' and 'Iron Man's Power Steak.'",
        "source": "Party Ideas 3",
    },
    {
        "text": "Decorate with iconic superhero logos and projections of Gotham and other superhero cities around the venue.",
        "source": "Party Ideas 4",
    },
    {
        "text": "Set up a photo booth with superhero costumes and props so guests can take pictures as their favorite heroes.",
        "source": "Party Ideas 5",
    },
]

source_docs = [
    Document(page_content=doc["text"], metadata={"source": doc["source"]})
    for doc in party_ideas
]

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50,
)
docs_processed = text_splitter.split_documents(source_docs)

party_planning_retriever = PartyPlanningRetrieverTool(docs=docs_processed)

# Agente solo con la base de conocimiento propia
agent = CodeAgent(
    tools=[party_planning_retriever],
    model=model,
    additional_authorized_imports=["json", "pandas"],
)

response = agent.run(
    "What ideas do we have for catering and decorations for the superhero party?"
)
print(response)

# Agente combinado: base propia + búsqueda web (integración de fuentes)
combined_agent = CodeAgent(
    tools=[party_planning_retriever, DuckDuckGoSearchTool()],
    model=model,
    max_steps=8,
    additional_authorized_imports=["json", "pandas"],
)

response = combined_agent.run(
    "First check our party planning knowledge base for catering ideas, "
    "then search the web for one extra luxury catering trend, and combine both."
)
print(response)
