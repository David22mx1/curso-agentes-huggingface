# Unidad 2.2. LlamaIndex

**Estado:** teoría completada. Las prácticas del apartado están preparadas para el entorno local (Ollama con `qwen3:8b`) y se publicarán en esta carpeta tras su ejecución y verificación.

LlamaIndex es un framework orientado a conectar modelos de lenguaje con datos propios. Su aportación diferencial frente a smolagents es la recuperación de información: indexar documentos y consultarlos desde el agente, de modo que las respuestas se apoyen en una fuente documental controlada y no solo en el conocimiento del modelo.

## Conceptos estudiados

- **Agentes y herramientas.** El agente recibe herramientas (funciones descritas al modelo) y decide en cada paso cuál invocar, siguiendo el mismo ciclo Thought → Action → Observation de la Unidad 1. La calidad de la descripción de cada herramienta determina la fiabilidad de esa elección.
- **Recuperación de información (RAG).** Los documentos se dividen en fragmentos, se convierten en vectores (*embeddings*) y se almacenan en un índice. Ante una consulta, se recuperan los fragmentos más relevantes y se incorporan al contexto del modelo antes de generar la respuesta. Expuesto como herramienta, el motor de consulta permite al agente responder sobre documentación propia con trazabilidad de la fuente.
- **Flujos de trabajo y varios agentes.** El apartado introduce la coordinación de agentes especializados: cada agente asume un ámbito (por ejemplo, consulta documental o cálculo) y un flujo orquesta el traspaso de la tarea entre ellos. La especialización reduce el conjunto de herramientas que cada agente debe considerar y facilita depurar cada parte por separado.
- **Estado y contexto.** El historial de la conversación y los resultados intermedios se mantienen como contexto del agente, lo que permite encadenar consultas y refinar respuestas entre pasos.

## Valoración técnica

LlamaIndex resulta especialmente adecuado cuando el agente debe trabajar sobre documentación propia: manuales, apuntes o bases de conocimiento internas. En ese escenario, el diseño del índice y de la recuperación pesa tanto como el modelo elegido. Frente a smolagents, el enfoque es menos minimalista y más orientado a aplicaciones de datos.

## Fuentes

- [Agents Course de Hugging Face — Unidad 2](https://huggingface.co/learn/agents-course/unit2/introduction)
- [Documentación de LlamaIndex](https://docs.llamaindex.ai/)
