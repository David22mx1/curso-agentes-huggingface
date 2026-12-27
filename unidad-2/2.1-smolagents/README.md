# Unidad 2.1 — smolagents

**Estado:** completada, incluido el cuestionario final.

Contenido del apartado: arquitectura de smolagents, agentes de código (`CodeAgent`) frente a agentes de llamada a herramientas en JSON, definición de herramientas con `@tool` y con la clase `Tool`, entorno de ejecución controlado e inspección de ejecuciones con OpenTelemetry y Langfuse.

## Material

- [Resumen del apartado](resumen.md)
- Prácticas:
  - [`3_playlist.py`](practicas/3_playlist.py) — `CodeAgent` con búsqueda web.
  - [`4_menu.py`](practicas/4_menu.py) — Herramienta propia con `@tool`.
  - [`5_tiempo_preparacion.py`](practicas/5_tiempo_preparacion.py) — Imports autorizados en el entorno de ejecución.
  - [`6_party_preparator.py`](practicas/6_party_preparator.py) — Agente completo con varias herramientas.
  - [`7_langfuse.py`](practicas/7_langfuse.py) — Inspección con OpenTelemetry y Langfuse (claves como marcadores de posición).
  - [`8_tool_calling.py`](practicas/8_tool_calling.py) — `ToolCallingAgent` (acciones JSON).
  - [`9_tool_catering.py`](practicas/9_tool_catering.py) y [`10_tool_superhero.py`](practicas/10_tool_superhero.py) — Herramientas con `@tool` y con subclase de `Tool`.
  - [`11_herramientas_predefinidas.py`](practicas/11_herramientas_predefinidas.py) — Herramientas predefinidas.
  - [`12_herramientas_compartidas.py`](practicas/12_herramientas_compartidas.py) y [`12b_herramientas_mcp.py`](practicas/12b_herramientas_mcp.py) — Herramientas compartidas y servidor MCP (opcionales externos desactivados).
  - [`13_retrieval_web.py`](practicas/13_retrieval_web.py) y [`14_retrieval_bm25.py`](practicas/14_retrieval_bm25.py) — Recuperación web y BM25.
  - [`15_multiagente_baseline.py`](practicas/15_multiagente_baseline.py) y [`16_multiagente_mapa.py`](practicas/16_multiagente_mapa.py) — Sistema multiagente; mapa validado con visión.
  - [`17_vision_imagenes.py`](practicas/17_vision_imagenes.py) y [`18_vision_navegador.py`](practicas/18_vision_navegador.py) — Visión sobre imágenes y agente navegador.

Instrucciones de ejecución en el [README principal](../../README.md#cómo-ejecutar).
