# Unidad 2.2. LlamaIndex

**Estado:** completada. Las prácticas del apartado (archivos 20–24) han sido ejecutadas y verificadas en local; véase la carpeta [`practicas/`](practicas/).

LlamaIndex es un framework orientado a conectar modelos de lenguaje con datos propios. Su aportación diferencial frente a smolagents es la recuperación de información: indexar documentos y consultarlos desde el agente, de modo que las respuestas se apoyen en una fuente documental controlada y no solo en el conocimiento del modelo.

## Conceptos estudiados

- **Agentes y herramientas.** El agente recibe herramientas (funciones descritas al modelo) y decide en cada paso cuál invocar, siguiendo el mismo ciclo Thought → Action → Observation de la Unidad 1. La calidad de la descripción de cada herramienta determina la fiabilidad de esa elección.
- **Recuperación de información (RAG).** Los documentos se dividen en fragmentos, se convierten en vectores (*embeddings*) y se almacenan en un índice. Ante una consulta, se recuperan los fragmentos más relevantes y se incorporan al contexto del modelo antes de generar la respuesta. Expuesto como herramienta, el motor de consulta permite al agente responder sobre documentación propia con trazabilidad de la fuente.
- **Flujos de trabajo y varios agentes.** El apartado introduce la coordinación de agentes especializados: cada agente asume un ámbito (por ejemplo, consulta documental o cálculo) y un flujo orquesta el traspaso de la tarea entre ellos. La especialización reduce el conjunto de herramientas que cada agente debe considerar y facilita depurar cada parte por separado.
- **Estado y contexto.** El historial de la conversación y los resultados intermedios se mantienen como contexto del agente, lo que permite encadenar consultas y refinar respuestas entre pasos.

## Valoración técnica

LlamaIndex resulta especialmente adecuado cuando el agente debe trabajar sobre documentación propia: manuales, apuntes o bases de conocimiento internas. En ese escenario, el diseño del índice y de la recuperación pesa tanto como el modelo elegido. Frente a smolagents, el enfoque es menos minimalista y más orientado a aplicaciones de datos.

## Prácticas del apartado

| Archivo | Qué trabaja |
| --- | --- |
| [`20_llamahub_ollama.py`](practicas/20_llamahub_ollama.py) | Primera llamada al modelo local desde LlamaIndex: configuración del cliente Ollama (temperatura, ventana de contexto, timeout) y respuesta completada. |
| [`21_componentes_rag.py`](practicas/21_componentes_rag.py) | Pipeline RAG completo: lectura de documentos, troceado con `SentenceSplitter`, embeddings locales, índice vectorial en Chroma, consultas y evaluación de la recuperación. |
| [`22_herramientas.py`](practicas/22_herramientas.py) | Herramientas como funciones (`FunctionTool`) y como motor de consultas (`QueryEngineTool`); Gmail y MCP quedan como opcionales desactivados. |
| [`23_agentes.py`](practicas/23_agentes.py) | Agentes con estado y sistema multiagente con traspaso entre especialistas (`AgentWorkflow`). |
| [`24_workflows.py`](practicas/24_workflows.py) | Workflows por eventos: pasos tipados, bucles, ramas y estado compartido entre pasos. |

## Decisiones de adaptación local

- **Embeddings locales con `nomic-embed-text`.** El curso usa servicios de pago para vectorizar; en local, el modelo de embeddings corre en Ollama y el índice se persiste en Chroma sin claves.
- **Un único event loop por archivo.** El cliente asíncrono de Ollama queda ligado al primer bucle de eventos: reutilizarlo tras un segundo `asyncio.run()` falla con «Event loop is closed». Las prácticas 23 y 24 se reestructuraron a un solo bucle para evitarlo.
- **Opcionales con servicios externos desactivados.** Gmail y los servidores MCP externos se dejan tras interruptores en el código: la práctica se ejecuta completa sin conectar ninguna cuenta.

## Fuentes

- [Agents Course de Hugging Face — Unidad 2](https://huggingface.co/learn/agents-course/unit2/introduction)
- [Documentación de LlamaIndex](https://docs.llamaindex.ai/)
