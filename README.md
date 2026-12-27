# Agentes de IA — Hugging Face Agents Course

[![Licencia: MIT](https://img.shields.io/badge/licencia-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg?logo=python&logoColor=white)](https://www.python.org/)
[![Estado](https://img.shields.io/badge/estado-en%20curso-orange.svg)](#progreso)
[![Ejecución](https://img.shields.io/badge/ejecuci%C3%B3n-local%20con%20Ollama-black.svg)](https://ollama.com/)

Repositorio de seguimiento del [Agents Course de Hugging Face](https://huggingface.co/learn/agents-course/): resúmenes técnicos por unidad y código de las prácticas, ejecutadas en local.

Soy estudiante de 2.º de SMR (Sistemas Microinformáticos y Redes) y el próximo curso iniciaré el Grado Superior de ASIR (Administración de Sistemas Informáticos en Red). Este repositorio documenta mi formación complementaria en agentes de IA: el trabajo de cada unidad, incluidos los ejercicios recomendados además de los obligatorios, con el código resultante y las notas de estudio correspondientes.

## Enfoque de trabajo

El curso utiliza por defecto la API de inferencia de Hugging Face. En este repositorio, las prácticas se ejecutan en local con [Ollama](https://ollama.com/) y el modelo `qwen3:8b`, conectado mediante `LiteLLMModel` de smolagents. El código de los agentes es el del curso; la única adaptación es el proveedor del modelo. Esta configuración permite ejecutar y depurar los agentes sin depender de créditos de inferencia y con control completo del entorno.

## Progreso

| Unidad | Contenido | Estado | Material |
| --- | --- | --- | --- |
| Unidad 1 | Fundamentos de los agentes de IA | ✅ Completada — 90 % en el cuestionario final | [Resumen](unidad-1/resumen.md) · [Prácticas](unidad-1/practicas/) |
| Unidad 2.1 | smolagents | ✅ Completada, incluido el cuestionario final | [Resumen](unidad-2/2.1-smolagents/resumen.md) · [Prácticas](unidad-2/2.1-smolagents/practicas/) |
| Unidad 2.2 | LlamaIndex | ✅ Teoría completada; prácticas preparadas | [Resumen](unidad-2/2.2-llamaindex/resumen.md) |
| Unidad 2.3 | LangGraph | 🔄 En curso; prácticas preparadas | [Resumen](unidad-2/2.3-langgraph/resumen.md) |
| Unidad 3 | Casos de uso | ⏳ Pendiente | — |
| Unidad 4 | Proyecto final (GAIA) | ⏳ Pendiente | — |

Las prácticas de la Unidad 2 (2.1–2.3) están preparadas y adaptadas al entorno local descrito; se incorporarán a cada carpeta a medida que se ejecuten y verifiquen.

## Prácticas publicadas

### Unidad 1 — Fundamentos

- [`1_biblioteca_ficticia.py`](unidad-1/practicas/1_biblioteca_ficticia.py) — Agente construido sobre una biblioteca mínima: *system prompt*, herramientas y ciclo Thought → Action → Observation.
- [`2_primer_agente.py`](unidad-1/practicas/2_primer_agente.py) — Primer agente con smolagents: búsqueda web y herramienta propia de hora por zona horaria.

### Unidad 2.1 — smolagents

- [`3_playlist.py`](unidad-2/2.1-smolagents/practicas/3_playlist.py) — `CodeAgent` con búsqueda web (DuckDuckGo).
- [`4_menu.py`](unidad-2/2.1-smolagents/practicas/4_menu.py) — Herramienta propia definida con el decorador `@tool`.
- [`5_tiempo_preparacion.py`](unidad-2/2.1-smolagents/practicas/5_tiempo_preparacion.py) — Imports autorizados en el entorno de ejecución (`additional_authorized_imports`).
- [`6_party_preparator.py`](unidad-2/2.1-smolagents/practicas/6_party_preparator.py) — Agente completo con varias herramientas, incluida una clase `Tool` propia.
- [`7_langfuse.py`](unidad-2/2.1-smolagents/practicas/7_langfuse.py) — Inspección de ejecuciones con OpenTelemetry y Langfuse. Las claves del archivo son marcadores de posición; deben sustituirse por credenciales propias fuera del repositorio (véase [`.env.example`](.env.example)).

## Stack técnico

| Área | Tecnología |
| --- | --- |
| Lenguaje | Python 3.10+ |
| Frameworks de agentes | smolagents (2.1) · LlamaIndex (2.2) · LangGraph (2.3) |
| Modelo local | Ollama con `qwen3:8b`, vía LiteLLM |
| Herramientas | Búsqueda web DuckDuckGo, visita de páginas web, herramientas propias con `@tool` y `Tool` |
| Observabilidad | OpenTelemetry y Langfuse |

## Cómo ejecutar

Requisitos: Python 3.10 o superior y [Ollama](https://ollama.com/) instalado y en marcha.

```bash
# 1. Descargar el modelo local
ollama pull qwen3:8b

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
    │   └── resumen.md
    └── 2.3-langgraph/
        ├── README.md
        └── resumen.md
```

## Autor

**David Carrillo Mazuelas** — estudiante de SMR, próximo alumno de ASIR.

- LinkedIn: [linkedin.com/in/david-carrillo-mazuelas-b8059a324](https://www.linkedin.com/in/david-carrillo-mazuelas-b8059a324/)
- GitHub: [github.com/David22mx1](https://github.com/David22mx1)

## Licencia y atribución

Código y notas bajo licencia [MIT](LICENSE). El contenido formativo de referencia pertenece al [Agents Course de Hugging Face](https://huggingface.co/learn/agents-course/), cuyos materiales se citan en las fuentes de cada resumen.
