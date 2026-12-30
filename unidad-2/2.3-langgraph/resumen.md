# Unidad 2.3. LangGraph

**Estado:** completada. Las prácticas del apartado (archivos 40–42) han sido ejecutadas y verificadas en local; véase la carpeta [`practicas/`](practicas/).

LangGraph modela el agente como un grafo de estados: nodos que ejecutan pasos, aristas que definen las transiciones entre ellos y un estado compartido que circula por el grafo. Frente a frameworks donde el bucle del agente es implícito, aquí el flujo es explícito y, por tanto, inspeccionable y controlable.

## Conceptos estudiados hasta el momento

- **Estado compartido.** Toda la información relevante de la ejecución (mensajes, resultados intermedios) vive en un estado tipado que cada nodo lee y actualiza. Es la única fuente de verdad del flujo.
- **Nodos y aristas.** Cada nodo es una función que realiza un paso: llamar al modelo, ejecutar una herramienta o transformar datos. Las aristas, incluidas las condicionales, determinan el siguiente nodo según el estado; así se expresa, por ejemplo, si el agente debe seguir usando herramientas o entregar la respuesta final.
- **Ciclo del agente como grafo.** El patrón ReAct (razonar, actuar con herramientas, observar el resultado) se implementa como un ciclo entre el nodo del modelo y el nodo de herramientas, con una condición de salida explícita y un límite de iteraciones.
- **Control y depuración.** Al ser el flujo un grafo declarado, es posible registrar el estado en cada paso, reproducir ejecuciones y acotar dónde se produce un error, aspectos relevantes en sistemas que deban operar de forma fiable.

## Valoración técnica

LangGraph aporta el mayor control de los tres frameworks de la Unidad 2, a cambio de más código de estructura. Es la opción adecuada cuando el flujo tiene ramas, validaciones o pasos obligatorios que no pueden quedar a criterio del modelo.

## Prácticas del apartado

| Archivo | Qué trabaja |
| --- | --- |
| [`40_building_blocks.py`](practicas/40_building_blocks.py) | Bloques básicos sin modelo: estado tipado, nodos y aristas condicionales que deciden el siguiente paso según el estado. |
| [`41_mail_sorting.py`](practicas/41_mail_sorting.py) | Clasificación de correo con ramas: detección de spam, categorización y borrador de respuesta, con el flujo completo declarado como grafo. |
| [`42_document_analysis.py`](practicas/42_document_analysis.py) | Agente ReAct de análisis de documentos: nodo de modelo, nodo de herramientas (`ToolNode`) y condición de salida explícita, con un modelo de visión para extraer texto de imágenes. |

## Decisiones de adaptación local

- **Dos modelos locales con papeles separados.** El razonamiento va con `qwen3:8b` y la extracción de texto de imágenes con `qwen2.5vl:7b`, en lugar del único modelo multimodal de pago del curso.
- **Temperatura 0 en clasificación.** En tareas de decisión (spam o no, categoría) se busca salida estable y reproducible, no creatividad.
- **El grafo como contrato del flujo.** Frente al bucle implícito de otros frameworks, aquí cada rama y cada condición de salida quedan declaradas: el comportamiento del agente se puede leer y auditar antes de ejecutarlo.

## Fuentes

- [Agents Course de Hugging Face — Unidad 2](https://huggingface.co/learn/agents-course/unit2/introduction)
- [Documentación de LangGraph](https://langchain-ai.github.io/langgraph/)
