# Agentes de IA — Hugging Face Agents Course

[![Licencia: MIT](https://img.shields.io/badge/licencia-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg?logo=python&logoColor=white)](https://www.python.org/)
[![Estado](https://img.shields.io/badge/estado-en%20curso-orange.svg)](#progreso)
[![Ejecución](https://img.shields.io/badge/ejecuci%C3%B3n-local%20con%20Ollama-black.svg)](https://ollama.com/)

Repositorio de seguimiento del [Agents Course de Hugging Face](https://huggingface.co/learn/agents-course/): resúmenes técnicos por unidad y código de las prácticas, ejecutadas en local.

## Enfoque de trabajo

El curso utiliza por defecto la API de inferencia de Hugging Face. En este repositorio, las prácticas se ejecutan en local con [Ollama](https://ollama.com/), lo que permite ejecutar y depurar los agentes sin depender de créditos de inferencia y con control completo del entorno.

> **Nota sobre el código:** las prácticas están adaptadas para ejecutarse en local con Ollama (`qwen3:8b`; `qwen2.5vl:7b` en visión y `nomic-embed-text` en embeddings), en lugar de los modelos y servicios que utiliza el curso por defecto. Por ello, el código puede cambiar respecto al original en la configuración del modelo y en ajustes menores de compatibilidad.

## Highlights técnicos

Decisiones de diseño tomadas al adaptar el curso a un entorno local reproducible:

- **Ejecución local con Ollama en lugar de la API de inferencia.** Sin créditos ni claves: cada práctica se puede ejecutar, depurar y repetir sin coste, a cambio de trabajar con modelos pequeños y asumir sus límites.
- **Modelo de 8B como opción por defecto, no el de 14B.** El `qwen3:14b` no cabe en los 8 GB de VRAM disponibles y parte del cálculo cae a CPU (un paso multiagente tardó 267 s). El `qwen3:8b` cabe entero en GPU y responde en decenas de segundos por paso; visión y embeddings usan modelos especializados (`qwen2.5vl:7b` y `nomic-embed-text`) en lugar de forzar un único modelo para todo.
- **Búsqueda web con DuckDuckGo en lugar de SerpAPI.** Mismo papel en el agente, sin clave ni cuenta externa; los servicios opcionales del curso (Hub, Gmail, MCP externos) quedan desactivados por defecto con interruptores explícitos en el código.
- **Observabilidad con OpenTelemetry y Langfuse.** Cada ejecución deja traza de pasos, herramientas, tokens y tiempos, lo que permite comparar ejecuciones y depurar el bucle del agente en lugar de mirar solo la respuesta final.
- **`additional_authorized_imports` como superficie de seguridad.** Un `CodeAgent` ejecuta código generado por el modelo: la lista de imports autorizados (con comodines `.*` solo donde la práctica lo necesita) es el mecanismo que acota qué puede importar ese código.
- **Recuperación según el caso: BM25 y embeddings.** La práctica 14 usa BM25 (léxico, sin modelo de embeddings) y el pipeline RAG de LlamaIndex usa vectores con Chroma; comparar ambos deja claro cuándo compensa cada enfoque.
- **Prácticas autocontenidas a propósito.** La configuración del modelo se repite en cada archivo en lugar de extraerse a un módulo común: cada práctica se puede copiar, ejecutar y estudiar de forma aislada, que es el objetivo de un repositorio de curso.

## Progreso

| Unidad | Contenido | Estado | Material |
| --- | --- | --- | --- |
| Unidad 1 | Fundamentos de los agentes de IA | ✅ Completada — 90 % en el cuestionario final | [Resumen](unidad-1/resumen.md) · [Prácticas](unidad-1/practicas/) |
| Unidad 2.1 | smolagents | ✅ Completada, incluido el cuestionario final | [Resumen](unidad-2/2.1-smolagents/resumen.md) · [Prácticas](unidad-2/2.1-smolagents/practicas/) |
| Unidad 2.2 | LlamaIndex | ✅ Completada, prácticas ejecutadas y verificadas | [Resumen](unidad-2/2.2-llamaindex/resumen.md) · [Prácticas](unidad-2/2.2-llamaindex/practicas/) |
| Unidad 2.3 | LangGraph | ✅ Completada, prácticas ejecutadas y verificadas | [Resumen](unidad-2/2.3-langgraph/resumen.md) · [Prácticas](unidad-2/2.3-langgraph/practicas/) |
| Unidad 3 | Casos de uso | ⏳ Pendiente | — |
| Unidad 4 | Proyecto final (GAIA) | ⏳ Pendiente | — |

Las 20 prácticas de la Unidad 2 (2.1–2.3) han sido ejecutadas y verificadas en el entorno local descrito.

## Prácticas publicadas

> La numeración conserva el orden de trabajo y deja huecos entre bloques (falta el 19 y se salta del 24 al 40) para poder insertar prácticas nuevas sin renumerar las ya publicadas.

### Unidad 1 — Fundamentos

- [`1_biblioteca_ficticia.py`](unidad-1/practicas/1_biblioteca_ficticia.py) — Agente construido sobre una biblioteca mínima: *system prompt*, herramientas y ciclo Thought → Action → Observation.
- [`2_primer_agente.py`](unidad-1/practicas/2_primer_agente.py) — Primer agente con smolagents: búsqueda web y herramienta propia de hora por zona horaria.

### Unidad 2.1 — smolagents

- [`3_playlist.py`](unidad-2/2.1-smolagents/practicas/3_playlist.py) — `CodeAgent` con búsqueda web (DuckDuckGo).
- [`4_menu.py`](unidad-2/2.1-smolagents/practicas/4_menu.py) — Herramienta propia definida con el decorador `@tool`.
- [`5_tiempo_preparacion.py`](unidad-2/2.1-smolagents/practicas/5_tiempo_preparacion.py) — Imports autorizados en el entorno de ejecución (`additional_authorized_imports`).
- [`6_party_preparator.py`](unidad-2/2.1-smolagents/practicas/6_party_preparator.py) — Agente completo con varias herramientas, incluida una clase `Tool` propia.
- [`7_langfuse.py`](unidad-2/2.1-smolagents/practicas/7_langfuse.py) — Inspección de ejecuciones con OpenTelemetry y Langfuse. Las claves del archivo son marcadores de posición; deben sustituirse por credenciales propias fuera del repositorio (véase [`.env.example`](.env.example)).
- [`8_tool_calling.py`](unidad-2/2.1-smolagents/practicas/8_tool_calling.py) — `ToolCallingAgent`: acciones como llamadas JSON frente a fragmentos de código.
- [`9_tool_catering.py`](unidad-2/2.1-smolagents/practicas/9_tool_catering.py) y [`10_tool_superhero.py`](unidad-2/2.1-smolagents/practicas/10_tool_superhero.py) — Herramientas propias con `@tool` y con subclase de `Tool`.
- [`11_herramientas_predefinidas.py`](unidad-2/2.1-smolagents/practicas/11_herramientas_predefinidas.py) — Caja de herramientas predefinidas de smolagents.
- [`12_herramientas_compartidas.py`](unidad-2/2.1-smolagents/practicas/12_herramientas_compartidas.py) y [`12b_herramientas_mcp.py`](unidad-2/2.1-smolagents/practicas/12b_herramientas_mcp.py) — Herramientas compartidas (LangChain, Hub) y colección de un servidor MCP. Opcionales con servicios externos, desactivadas por defecto.
- [`13_retrieval_web.py`](unidad-2/2.1-smolagents/practicas/13_retrieval_web.py) y [`14_retrieval_bm25.py`](unidad-2/2.1-smolagents/practicas/14_retrieval_bm25.py) — Agentes de recuperación: web y base de conocimiento propia con BM25.
- [`15_multiagente_baseline.py`](unidad-2/2.1-smolagents/practicas/15_multiagente_baseline.py) y [`16_multiagente_mapa.py`](unidad-2/2.1-smolagents/practicas/16_multiagente_mapa.py) — Sistema multiagente con agente web gestionado; el segundo genera un mapa y lo valida con un modelo de visión.
- [`17_vision_imagenes.py`](unidad-2/2.1-smolagents/practicas/17_vision_imagenes.py) y [`18_vision_navegador.py`](unidad-2/2.1-smolagents/practicas/18_vision_navegador.py) — Agente con visión sobre imágenes y agente navegador (Selenium y Helium) con capturas por paso.

### Unidad 2.2 — LlamaIndex

- [`20_llamahub_ollama.py`](unidad-2/2.2-llamaindex/practicas/20_llamahub_ollama.py) — Primera llamada al modelo local desde LlamaIndex.
- [`21_componentes_rag.py`](unidad-2/2.2-llamaindex/practicas/21_componentes_rag.py) — Pipeline RAG completo: documentos, troceado, Chroma, índice, consultas y evaluación.
- [`22_herramientas.py`](unidad-2/2.2-llamaindex/practicas/22_herramientas.py) — Herramientas: funciones, motor de consultas y utilidades (Gmail y MCP opcionales, desactivados).
- [`23_agentes.py`](unidad-2/2.2-llamaindex/practicas/23_agentes.py) — Agentes con estado y sistema multiagente con traspaso entre especialistas.
- [`24_workflows.py`](unidad-2/2.2-llamaindex/practicas/24_workflows.py) — Workflows por eventos: pasos, bucles, ramas y estado compartido.

### Unidad 2.3 — LangGraph

- [`40_building_blocks.py`](unidad-2/2.3-langgraph/practicas/40_building_blocks.py) — Bloques básicos: estado, nodos y aristas.
- [`41_mail_sorting.py`](unidad-2/2.3-langgraph/practicas/41_mail_sorting.py) — Clasificación de correo con ramas condicionales.
- [`42_document_analysis.py`](unidad-2/2.3-langgraph/practicas/42_document_analysis.py) — Agente ReAct de análisis de documentos.

## Stack técnico

| Área | Tecnología |
| --- | --- |
| Lenguaje | Python 3.10+ |
| Frameworks de agentes | smolagents (2.1) · LlamaIndex (2.2) · LangGraph (2.3) |
| Modelo local | Ollama con `qwen3:8b` (visión: `qwen2.5vl:7b`; embeddings: `nomic-embed-text`) |
| Herramientas | Búsqueda web DuckDuckGo, visita de páginas, herramientas propias, MCP, RAG (BM25 y Chroma) y navegador con Selenium/Helium |
| Observabilidad | OpenTelemetry y Langfuse |

## Cómo ejecutar

Requisitos: Python 3.10 o superior y [Ollama](https://ollama.com/) instalado y en marcha.

```bash
# 1. Descargar los modelos locales
ollama pull qwen3:8b
ollama pull qwen2.5vl:7b        # solo prácticas de visión
ollama pull nomic-embed-text    # solo prácticas RAG de LlamaIndex

# 2. Crear y activar el entorno virtual
python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# Linux / macOS:
source .venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Ejecutar una práctica
python unidad-1/practicas/2_primer_agente.py
```

Para la práctica de Langfuse, copiar `.env.example` como `.env` y completar las claves propias. El archivo `.env` está excluido del repositorio mediante `.gitignore`.

## Estructura del repositorio

```text
curso-agentes-huggingface/
├── README.md
├── LICENSE
├── requirements.txt
├── .env.example
├── unidad-1/
│   ├── README.md
│   ├── resumen.md
│   └── practicas/
└── unidad-2/
    ├── README.md
    ├── 2.1-smolagents/
    │   ├── README.md
    │   ├── resumen.md
    │   └── practicas/
    ├── 2.2-llamaindex/
    │   ├── README.md
    │   ├── resumen.md
    │   └── practicas/
    └── 2.3-langgraph/
        ├── README.md
        ├── resumen.md
        └── practicas/
```

## Autor

**David Carrillo Mazuelas** — sistemas, redes e inteligencia artificial.

- LinkedIn: [linkedin.com/in/david-carrillo-mazuelas-b8059a324](https://www.linkedin.com/in/david-carrillo-mazuelas-b8059a324/)
- GitHub: [github.com/David22mx1](https://github.com/David22mx1)

## Licencia y atribución

Código y notas bajo licencia [MIT](LICENSE). El contenido formativo de referencia pertenece al [Agents Course de Hugging Face](https://huggingface.co/learn/agents-course/), cuyos materiales se citan en las fuentes de cada resumen.
