# Unidad 1. Fundamentos de los agentes de IA

Mi resumen de la primera unidad del curso, que completé con un 90 % en el test final.

La idea central que me quedo: un LLM por sí solo genera texto. Un agente es el sistema completo que rodea a ese modelo: le da un objetivo, herramientas para actuar sobre un entorno y un bucle que le permite observar el resultado de cada acción y decidir el siguiente paso.

## Qué es un agente

El curso lo define así: un agente es un sistema que aprovecha un modelo de IA para interactuar con su entorno con el fin de alcanzar un objetivo definido por el usuario; combina razonamiento, planificación y ejecución de acciones, a menudo mediante herramientas externas, para completar tareas.

Tiene dos partes:

- **El cerebro:** el modelo de IA, normalmente un LLM. Interpreta la instrucción en lenguaje natural, razona, planifica y decide qué acción tomar según la situación.
- **El cuerpo:** las capacidades y herramientas con las que está equipado para actuar: buscar en la web, consultar una base de datos, enviar un correo, ejecutar código, generar una imagen. El alcance de sus acciones depende de ese equipamiento.

El ejemplo del curso es Alfred, un agente al que se le pide un café. Alfred entiende la petición, planifica los pasos (ir a la cocina, usar la cafetera, preparar el café, traerlo), actúa usando una herramienta (la cafetera) y entrega el resultado. Trasladado a software: la petición es mi mensaje, la planificación es el razonamiento del LLM y la cafetera es una función de Python, una API o un buscador.

Se llama «agente» por la **agencia** (*agency*): la capacidad de interactuar con el entorno, no solo de responder texto. Y la agencia es un espectro, no un interruptor:

| Nivel | Qué controla la salida del modelo | Nombre | Ejemplo |
| --- | --- | --- | --- |
| ☆☆☆ | Nada del flujo del programa | Procesador simple | `process_llm_output(respuesta)` |
| ★☆☆ | Una bifurcación básica | Router | `if decision(): ruta_a() else: ruta_b()` |
| ★★☆ | Qué función se ejecuta y con qué argumentos | Tool caller | `run_function(tool_elegida, args)` |
| ★★★ | La iteración: seguir o parar | Agente multipaso | `while debe_continuar(): siguiente_paso()` |
| ★★★ | Lanzar otro flujo agéntico | Multiagente | `if condicion(): execute_agent()` |

## Cómo actúa un LLM sobre el entorno

Un LLM solo recibe texto y genera texto. No puede, por sí mismo, crear una imagen, consultar el tiempo actual ni enviar un correo. Cuando un chat genera una imagen, es porque sus desarrolladores implementaron una herramienta de generación de imágenes que el modelo puede invocar. El modelo decide y escribe la llamada; el programa que lo rodea la ejecuta.

Una **acción** no es lo mismo que una **herramienta**: la acción es el paso que el agente decide dar, y la herramienta es la capacidad concreta que usa. Una acción puede encadenar varias herramientas.

Ejemplo del curso: pedir a un asistente personal «envía un correo a mi jefe para aplazar la reunión de hoy». Se le da una herramienta en Python:

```python
def send_message_to(recipient, message):
    """Útil para enviar un correo a un destinatario"""
    ...
```

Y el LLM, cuando lo necesita, genera la llamada:

```python
send_message_to("Manager", "Can we postpone today's meeting?")
```

Consecuencia práctica que me apunto: el diseño de las herramientas tiene un impacto enorme en la calidad del agente. Algunas tareas exigen herramientas muy específicas; otras se resuelven con herramientas generales como `web_search`.

Aplicaciones que cita el curso:

- **Asistentes virtuales** (Siri, Alexa, Google Assistant): interpretan la consulta, recuperan información y ejecutan acciones como recordatorios, mensajes o control de dispositivos.
- **Chatbots de atención al cliente:** responden, guían en la resolución de problemas, abren incidencias en bases de datos internas o completan transacciones.
- **NPC en videojuegos:** personajes no jugadores que responden según el contexto y se adaptan al jugador, en lugar de seguir árboles de comportamiento rígidos.

También puede usarse otro tipo de modelo como núcleo, por ejemplo un VLM (Vision Language Model), que además entiende imágenes. La unidad se centra en LLM.

## Qué es un LLM

Un LLM es un modelo de IA especializado en entender y generar lenguaje humano, entrenado con enormes cantidades de texto hasta aprender patrones, estructura y matices del lenguaje. La mayoría se basa en la arquitectura Transformer, construida sobre el mecanismo de atención, que se popularizó desde BERT (Google, 2018). Ejemplos conocidos: GPT-4 de OpenAI, Llama de Meta o Gemini de Google.

Su principio es simple y muy eficaz: **predecir el siguiente token** dada la secuencia de tokens anteriores. Un token es la unidad de información con la que trabaja el modelo: no siempre es una palabra completa; puede ser un fragmento de palabra, un signo o una palabra entera, según el tokenizador.

```text
«La capital de Francia es»  →  el modelo calcula probabilidades  →  «París»
```

El proceso es autorregresivo: la salida de una pasada se convierte en entrada de la siguiente. El bucle continúa hasta que el modelo predice el token especial de fin de secuencia, EOS (End Of Sequence), y entonces se detiene.

### Modelo base frente a modelo instruct

| | Modelo base | Modelo instruct |
| --- | --- | --- |
| Entrenamiento | Texto en bruto, a predecir el siguiente token | Ajuste fino (*fine-tuning*) específico para seguir instrucciones y conversar |
| Comportamiento | Completa texto; no está orientado a obedecer peticiones | Responde como asistente en una conversación |
| Ejemplo del curso | SmolLM2-135M | SmolLM2-135M-Instruct |

Para que un modelo se comporte como instruct hay que formatear los prompts de forma consistente y comprensible para él. Ahí entran las plantillas de chat.

Lo que esto significa para un agente: todo lo que el agente «piensa» y «decide» es, por debajo, generación de tokens. Por eso el formato de salida importa tanto: si el modelo escribe la acción en un formato que el programa puede interpretar, el sistema funciona; si no, la acción no se puede ejecutar.

## Mensajes, tokens especiales y plantillas de chat

En una interfaz de chat parece que intercambio mensajes con el modelo, pero es una abstracción de la interfaz: antes de entrar en el LLM, todos los mensajes de la conversación se concatenan y formatean en un único prompt. El modelo no «recuerda» la conversación; la lee entera cada vez.

### Los tres roles

| Rol | Función | Ejemplo |
| --- | --- | --- |
| `system` | Define cómo debe comportarse el modelo. Son instrucciones persistentes que guían toda la interacción. En un agente, además, informa de las herramientas disponibles, del formato de las acciones y de cómo segmentar el razonamiento. | «Eres un asistente útil con acceso a herramientas.» |
| `user` | La petición o pregunta de la persona. | «Necesito ayuda con mi pedido.» |
| `assistant` | Las respuestas anteriores del modelo, que mantienen el contexto. | «Claro, ¿me das el número de pedido?» |

```python
conversation = [
    {"role": "system", "content": "You are a helpful AI assistant."},
    {"role": "user", "content": "I need help with my order"},
    {"role": "assistant", "content": "Could you provide your order number?"},
]
```

### Tokens especiales

Cada LLM tiene tokens especiales propios que abren y cierran los componentes estructurados de su generación: inicio y fin de secuencia, de mensaje o de respuesta. El más importante es EOS. Su forma varía mucho entre proveedores, y también delimitan dónde empieza y termina cada turno de la conversación.

### Plantillas de chat (*chat templates*)

Son el puente entre la lista de mensajes y el formato exacto que espera cada modelo. La misma conversación se formatea distinto según el modelo. En SmolLM2:

```text
<|im_start|>system
You are a helpful AI assistant named SmolLM<|im_end|>
<|im_start|>user
I need help with my order<|im_end|>
<|im_start|>assistant
I'd be happy to help...<|im_end|>
```

En Llama 3.2, en cambio, aparecen tokens como `<|begin_of_text|>`, `<|start_header_id|>` y `<|eot_id|>`. En `transformers` la plantilla es código Jinja2 y se aplica con `tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)`; `add_generation_prompt` añade el inicio del turno del asistente.

## Herramientas

Una herramienta es una función que se le entrega al LLM y que debe cumplir un objetivo claro. Es la vía por la que el agente sale del texto y actúa sobre el entorno.

| Herramienta | Para qué sirve |
| --- | --- |
| Búsqueda web | Obtener información actualizada de internet |
| Generación de imágenes | Crear imágenes a partir de descripciones de texto |
| Recuperación (*retrieval*) | Traer información de una fuente externa |
| Interfaz de API | Interactuar con una API externa: GitHub, YouTube, Spotify… |

Una herramienta se compone de:

- Una descripción textual de lo que hace la función.
- Un *callable*: el código que ejecuta la acción.
- Argumentos con tipos: qué entradas espera y de qué tipo.
- Opcionalmente, salidas con tipos: qué devuelve.

Como el modelo solo lee texto, las herramientas se le describen textualmente dentro del *system prompt*. Hay que ser muy preciso en dos cosas: qué hace la herramienta y qué entradas exactas espera. Por eso las descripciones usan estructuras expresivas y precisas, como lenguajes de programación o JSON.

Ejemplo del curso, una calculadora que multiplica dos enteros:

```python
def calculator(a: int, b: int) -> int:
    return a * b
```

Y su descripción para el modelo:

```text
Tool Name: calculator, Description: Multiply two integers.,
Arguments: a: int, b: int, Outputs: int
```

Esa descripción es lo que el LLM conoce de la herramienta: al leerla en su entrada, sabe qué debe pasarle y qué esperar de vuelta. El curso muestra además una clase genérica `Tool` ficticia, parecida a las implementaciones reales, que guarda nombre, descripción, función, argumentos y salidas, y genera esa representación en texto automáticamente.

Mi regla de oro de esta parte: si la descripción es ambigua, el modelo elegirá mal la herramienta o le pasará mal los argumentos. Describir bien una herramienta es programar el comportamiento del agente.

## El ciclo Thought → Action → Observation

Es el bucle central de todo agente. Se repite hasta que el objetivo está cumplido o se alcanza un límite de pasos.

```text
THOUGHT (razonar y planificar) → ACTION (actuar con herramientas) → OBSERVATION (integrar el resultado) → …
```

### Thought: razonamiento interno

El agente usa el LLM para analizar la información de su prompt: es su monólogo interno. Le sirve para valorar lo observado, elegir la siguiente acción, dividir un problema complejo en pasos y ajustar el plan cuando llega información nueva. Tipos de pensamiento habituales: planificación, análisis, toma de decisiones, resolución de problemas, integración de memoria, autorreflexión, fijación de objetivos y priorización.

Dos técnicas de prompting relacionadas:

- **Chain-of-Thought (CoT):** pedir al modelo que piense paso a paso antes de responder. Mejora el razonamiento, pero no usa herramientas externas.
- **ReAct (Reasoning + Acting):** alterna pensamiento, acción con herramienta y observación del resultado. Es el patrón del ciclo de esta unidad.

### Action: actuar sobre el entorno

El modelo escribe la acción en un formato acordado y el framework la procesa en tres pasos: parsear la acción para identificar qué función llamar y con qué argumentos, ejecutarla y añadir el resultado como observación. Es el enfoque *stop and parse*: la generación se detiene tras la acción para que el programa la interprete y la ejecute, en lugar de que el modelo siga escribiendo e invente el resultado.

Según el formato de la acción se distinguen agentes JSON (la acción es un bloque JSON), agentes de código (la acción es código ejecutable, como `CodeAgent`) y agentes de llamada a funciones (*function calling*, una acción por mensaje).

### Observation: integrar la respuesta del entorno

El resultado de la herramienta se añade al historial de mensajes. En el siguiente pensamiento, el modelo ya razona con ese dato real: confirma si va bien, corrige si algo falló y decide si necesita otro paso o ya puede dar la respuesta final.

## El ciclo en un ejemplo completo

Petición: «¿Qué tiempo hace ahora en París y qué ropa me recomiendas?». El agente tiene una herramienta `get_weather`.

```text
Thought: Necesito el tiempo actual en París antes de recomendar ropa.
Action: {"action": "get_weather", "action_input": {"location": "Paris"}}
Observation: 18 °C y nublado.
Thought: Ya tengo el dato. Con 18 °C y nubes, recomiendo una chaqueta ligera.
Final Answer: En París hay 18 °C y está nublado; lleva una chaqueta ligera.
```

Qué ha pasado por dentro, paso a paso:

1. El *system prompt* ya contenía la descripción de `get_weather` y las instrucciones del ciclo.
2. El LLM generó el Thought y la Action en el formato JSON acordado, y la generación se detuvo.
3. El framework parseó el JSON, llamó a la función real y obtuvo «18 °C y nublado».
4. Ese resultado se añadió al historial como Observation, y el historial completo volvió a entrar en el modelo como prompt.
5. Con el dato en contexto, el modelo generó la respuesta final y el bucle terminó.

La clave que no tengo que perder: el modelo nunca ejecutó nada. Escribió texto con forma de llamada; quien ejecutó fue el programa que lo rodea. Por eso el control de permisos, la validación de argumentos y los límites de pasos viven en ese programa, no en el LLM.

El bucle termina cuando:

- El modelo produce la respuesta final en el formato indicado.
- Se alcanza el máximo de pasos configurado, para evitar bucles infinitos y gasto sin control.
- Si una herramienta falla, el error también puede devolverse como observación para que el agente reintente con otro enfoque.

## Biblioteca de agentes ficticia y primer agente con smolagents

El curso es agnóstico respecto a frameworks: quiere centrarse en los conceptos y no en los detalles de una librería concreta. Por eso la Unidad 1 usa una biblioteca de agente ficticia (*dummy agent library*) y una API serverless sencilla para acceder al LLM. La idea que demuestra es que el núcleo de cualquier librería de agentes es añadir información al *system prompt*: la descripción de las herramientas y las instrucciones del ciclo Thought → Action → Observation, con un formato fijo de salida y una respuesta final marcada.

Para llamar al modelo se usa la API serverless de Hugging Face con `InferenceClient` y su método de chat, que es el recomendado porque aplica correctamente la plantilla de chat de cada modelo y facilita cambiar de modelo sin reescribir el código. En mi caso, como la cuenta gratuita no tiene créditos de inferencia, hago las prácticas en local con Ollama.

**smolagents** es la librería de Hugging Face para construir agentes con poco código. Se centra en `CodeAgent`, un tipo de agente que realiza sus acciones mediante bloques de código Python y observa los resultados ejecutando ese código. Por dentro se comporta igual que el agente ficticio: piensa, actúa y observa en ciclo hasta llegar a la respuesta final.

Para construir un agente hacen falta, como mínimo, dos elementos:

- `tools`: la lista de herramientas a las que el agente tiene acceso.
- `model`: el LLM que actúa como motor del agente.

En el tutorial de la unidad, el agente se publica en un Space de Hugging Face y puede usar herramientas como búsqueda web con DuckDuckGo, generación de imágenes o consulta de la hora en una zona horaria, además de herramientas propias definidas con el decorador `@tool`, donde importan los tipos de entrada y salida y un *docstring* bien formado que describa cada argumento.

Nota de seguridad que me apunto: ejecutar código generado por un LLM exige precaución. Debe hacerse en entornos controlados y con permisos mínimos, porque una instrucción maliciosa o un error del modelo se convierten en código real ejecutándose.

## Errores típicos al empezar

- Creer que el LLM ejecuta las herramientas. Solo escribe la llamada; ejecuta el programa que lo rodea.
- Confundir acción con herramienta. Una acción puede usar varias herramientas.
- Describir mal una herramienta. Sin descripción clara ni tipos precisos, el modelo la usa mal.
- Pensar que el modelo recuerda la conversación. Lee el historial completo, concatenado en un prompt, en cada llamada.
- Usar la plantilla de chat de otro modelo. Cada modelo espera sus tokens especiales; un formato incorrecto degrada o rompe la respuesta.
- Dejar que el modelo escriba la observación. Sin parada tras la acción, puede inventarse el resultado de la herramienta.
- Sin límite de pasos. El bucle puede no terminar y consumir tiempo y créditos.

## Glosario

| Término | Significado |
| --- | --- |
| Agente | Sistema que usa un modelo de IA para interactuar con su entorno y alcanzar un objetivo |
| Agencia | Grado de control que la salida del modelo tiene sobre el flujo del programa |
| LLM | Modelo de lenguaje grande; predice el siguiente token |
| Token | Unidad de información con la que trabaja el modelo |
| EOS | Token especial de fin de secuencia |
| Chat template | Plantilla que convierte la lista de mensajes en el prompt exacto de cada modelo |
| System prompt | Instrucciones persistentes; en agentes incluye herramientas y formato del ciclo |
| Herramienta | Función descrita al modelo para que pueda invocarla |
| Thought / Action / Observation | Razonamiento, actuación y resultado integrado en cada vuelta del bucle |
| ReAct | Patrón que alterna razonamiento y actuación con herramientas |
| CodeAgent | Agente de smolagents que actúa escribiendo y ejecutando código |

## Para repasar en un minuto

Agente = LLM que razona y planifica + herramientas que actúan + bucle Thought → Action → Observation que integra resultados hasta la respuesta final. El *system prompt* lleva las herramientas y el formato; la plantilla de chat convierte los mensajes en el prompt que el modelo entiende.

## Fuentes

- [Qué es un agente](https://huggingface.co/learn/agents-course/unit1/what-are-agents)
- [Mensajes y tokens especiales](https://huggingface.co/learn/agents-course/unit1/messages-and-special-tokens)
- [Herramientas](https://huggingface.co/learn/agents-course/unit1/tools)
- [Biblioteca de agentes ficticia](https://huggingface.co/learn/agents-course/unit1/dummy-agent-library)
- [Primer agente con smolagents](https://huggingface.co/learn/agents-course/unit1/tutorial)
