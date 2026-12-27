import os

from smolagents import CodeAgent, LiteLLMModel, Tool

model = LiteLLMModel(
    model_id="ollama_chat/qwen3:8b",
    api_base="http://localhost:11434",
    num_ctx=8192,
    temperature=0.5,
)

# --- Interruptores: pon True solo en lo que quieras probar de verdad ---
PROBAR_LANGCHAIN = False   # necesita clave de SerpAPI (cuenta externa)
PROBAR_SPACE = False       # ejecuta un Space ajeno en Hugging Face
PUBLICAR_EN_HUB = False    # publica TU herramienta en tu cuenta de Hugging Face

if PROBAR_LANGCHAIN:
    os.environ["SERPAPI_API_KEY"] = "TU_CLAVE_SERPAPI_AQUI"
    # load_tools ya no existe en LangChain actual: se envuelve SerpAPIWrapper
    from langchain_community.utilities import SerpAPIWrapper
    from langchain_core.tools import Tool as LangChainTool

    serpapi = SerpAPIWrapper()
    langchain_tool = LangChainTool(
        name="serpapi_search",
        description="Searches the web with SerpAPI.",
        func=serpapi.run,
    )
    search_tool = Tool.from_langchain(langchain_tool)
    agent = CodeAgent(
        tools=[search_tool],
        model=model,
        additional_authorized_imports=["json", "pandas"],
    )
    print(agent.run("Search for luxury superhero-themed party ideas."))

if PROBAR_SPACE:
    # Sustituye por el Space que quieras usar como herramienta.
    space_tool = Tool.from_space(
        "TU_USUARIO/TU_SPACE_AQUI",
        name="space_tool",
        description="Herramienta importada desde un Space de Hugging Face.",
    )
    # Alternativa equivalente para herramientas publicadas en el Hub:
    # from smolagents import load_tool
    # space_tool = load_tool("TU_USUARIO/TU_HERRAMIENTA_AQUI", trust_remote_code=True)
    agent = CodeAgent(
        tools=[space_tool],
        model=model,
        additional_authorized_imports=["json", "pandas"],
    )
    print(agent.run("Use the space tool to help plan the party."))

if PUBLICAR_EN_HUB:
    # Reutiliza la clase del archivo 10: impórtala o pégala encima de este bloque.
    # party_theme_tool.push_to_hub(
    #     "TU_USUARIO_HF/superhero-party-theme",
    #     token="TU_TOKEN_HF_AQUI",
    # )
    print("Descomenta las líneas de push_to_hub y pon tu usuario y token.")

if not (PROBAR_LANGCHAIN or PROBAR_SPACE or PUBLICAR_EN_HUB):
    print("Nada activado: este archivo es opcional. Lee los comentarios y activa lo que quieras.")
