# Unidad 2.3. LangGraph

**Estado:** en curso. Las prácticas del apartado están preparadas para el entorno local (Ollama con `qwen3:8b`) y se publicarán en esta carpeta tras su ejecución y verificación.

LangGraph modela el agente como un grafo de estados: nodos que ejecutan pasos, aristas que definen las transiciones entre ellos y un estado compartido que circula por el grafo. Frente a frameworks donde el bucle del agente es implícito, aquí el flujo es explícito y, por tanto, inspeccionable y controlable.

## Conceptos estudiados hasta el momento

- **Estado compartido.** Toda la información relevante de la ejecución (mensajes, resultados intermedios) vive en un estado tipado que cada nodo lee y actualiza. Es la única fuente de verdad del flujo.
- **Nodos y aristas.** Cada nodo es una función que realiza un paso: llamar al modelo, ejecutar una herramienta o transformar datos. Las aristas, incluidas las condicionales, determinan el siguiente nodo según el estado; así se expresa, por ejemplo, si el agente debe seguir usando herramientas o entregar la respuesta final.
- **Ciclo del agente como grafo.** El patrón ReAct (razonar, actuar con herramientas, observar el resultado) se implementa como un ciclo entre el nodo del modelo y el nodo de herramientas, con una condición de salida explícita y un límite de iteraciones.
- **Control y depuración.** Al ser el flujo un grafo declarado, es posible registrar el estado en cada paso, reproducir ejecuciones y acotar dónde se produce un error, aspectos relevantes en sistemas que deban operar de forma fiable.

## Valoración técnica

LangGraph aporta el mayor control de los tres frameworks de la Unidad 2, a cambio de más código de estructura. Es la opción adecuada cuando el flujo tiene ramas, validaciones o pasos obligatorios que no pueden quedar a criterio del modelo.

## Fuentes

- [Agents Course de Hugging Face — Unidad 2](https://huggingface.co/learn/agents-course/unit2/introduction)
- [Documentación de LangGraph](https://langchain-ai.github.io/langgraph/)
