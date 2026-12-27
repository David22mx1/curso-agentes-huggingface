# Unidad 2.1. smolagents

Resumen del apartado, completado incluido el cuestionario final: introducción a smolagents, agentes que usan código e inspección de ejecuciones con OpenTelemetry y Langfuse.

El caso práctico de referencia es Alfred, el agente presentado en la Unidad 1, implementado en este apartado con smolagents. Su tarea es organizar un evento, y los ejemplos del curso se articulan en torno a ella: selección de música, preparación del menú y cálculo de tiempos.

## Qué es smolagents y por qué usarlo

smolagents es la librería de Hugging Face para construir agentes: un framework ligero y sencillo que le da al LLM agencia para interactuar con el mundo real, como buscar en la web o generar imágenes.

Sus ventajas principales:

- **Simplicidad:** poco código y pocas abstracciones, fácil de entender, adoptar y ampliar.
- **Soporte flexible de modelos:** funciona con cualquier LLM, a través de las herramientas de Hugging Face o de APIs externas.
- **Enfoque en código:** soporte de primera clase para agentes que escriben sus acciones directamente en código, sin necesidad de parsear y simplificando la llamada a herramientas.
- **Integración con el Hub:** se integra con Hugging Face Hub y permite usar Spaces de Gradio como herramientas.

Resulta adecuado cuando se requiere una solución ligera y mínima, con experimentación rápida sin configuraciones complejas y una lógica de aplicación sencilla. La Unidad 2 estudia además LlamaIndex y LangGraph; la elección entre frameworks depende de los requisitos de cada proyecto.

### Código frente a JSON

En otros frameworks el agente escribe sus acciones en JSON, y el sistema tiene que parsear ese JSON para saber qué herramienta ejecutar. smolagents se centra en llamadas a herramientas **en código**: la salida del modelo se ejecuta directamente, sin parseo intermedio.

### Tipos de agente

Los agentes de smolagents son agentes multipaso (`MultiStepAgent`): en cada paso hacen un pensamiento y una llamada a herramienta con su ejecución. Hay dos tipos:

- **`CodeAgent`:** el tipo principal. Escribe sus acciones en código Python.
- **`ToolCallingAgent`:** escribe sus llamadas a herramientas en JSON.

Las herramientas se definen con el decorador `@tool` envolviendo una función de Python, o con la clase `Tool`.

### Cómo se conecta el modelo

smolagents admite cualquier modelo invocable que cumpla ciertos criterios, y trae clases ya hechas para conectar:

- **`TransformersModel`:** ejecuta un pipeline local de `transformers`.
- **`InferenceClientModel`:** llamadas a la inferencia serverless de Hugging Face o a proveedores externos.
- **`LiteLLMModel`:** usa LiteLLM para hablar con muchos proveedores.
- **`OpenAIServerModel`:** conecta con cualquier servicio que ofrezca una interfaz tipo API de OpenAI.
- **`AzureOpenAIServerModel`:** para despliegues de Azure OpenAI.

En este repositorio se utiliza `LiteLLMModel` conectado a Ollama en local con `qwen3:8b`. El resto del código es el del curso.

## Agentes que usan código (CodeAgent)

Los agentes de código son el tipo por defecto en smolagents. Generan las llamadas a herramientas en Python, y eso hace las acciones eficientes, expresivas y precisas: se reducen los pasos necesarios, las operaciones complejas se simplifican y se puede reutilizar código ya existente. Todo el framework son unas 1.000 líneas de código.

### Por qué código y no JSON

En un agente multipaso, el LLM escribe y ejecuta acciones, normalmente llamadas a herramientas externas. El enfoque tradicional usa JSON para indicar el nombre de la herramienta y sus argumentos como texto, y el sistema tiene que parsearlo para decidir qué ejecutar.

Pero la investigación muestra que los LLM trabajan mejor escribiendo código directamente (es la idea del paper *Executable Code Actions Elicit Better LLM Agents*). Ventajas de escribir las acciones en código:

- **Componibilidad:** combinar y reutilizar acciones es fácil.
- **Gestión de objetos:** se trabaja directamente con estructuras complejas, como imágenes.
- **Generalidad:** se puede expresar cualquier tarea computable.
- **Natural para los LLM:** en sus datos de entrenamiento ya hay código de calidad.

### Cómo funciona un CodeAgent por dentro

`CodeAgent.run()` sigue el marco ReAct de la Unidad 1. La abstracción principal es `MultiStepAgent`, y `CodeAgent` es un tipo especial de él. El agente actúa en un ciclo de pasos, y las variables y el conocimiento que va acumulando se guardan en un registro de ejecución:

1. El *system prompt* se guarda en un `SystemPromptStep` y la petición del usuario en un `TaskStep`.
2. Después se repite este bucle:
   - `agent.write_memory_to_messages()` convierte el registro del agente en una lista de mensajes de chat que el LLM puede leer.
   - Esos mensajes se envían al modelo, que genera una respuesta.
   - La respuesta se parsea para extraer la acción, que en un `CodeAgent` es un fragmento de código.
   - La acción se ejecuta.
   - El resultado se guarda en la memoria en un `ActionStep`.
3. Al final de cada paso, si el agente tiene funciones en `agent.step_callback`, se ejecutan.

### Los ejemplos del apartado

**Elegir la playlist de la fiesta.** Un agente con la herramienta de búsqueda de DuckDuckGo. Para asignar una herramienta al agente, se incluye en la lista `tools` al crearlo:

```python
from smolagents import CodeAgent, DuckDuckGoSearchTool, InferenceClientModel

agent = CodeAgent(tools=[DuckDuckGoSearchTool()], model=InferenceClientModel())

agent.run("Search for the best music recommendations for a party at the Wayne's mansion.")
```

La ejecución muestra la traza de los pasos y el código Python generado por el agente, por ejemplo:

```python
results = web_search(query="best music for a Batman party")
print(results)
```

**Preparar el menú con una herramienta propia.** Con el decorador `@tool` se define una función como herramienta y se añade a la lista `tools`:

```python
from smolagents import CodeAgent, tool, InferenceClientModel

@tool
def suggest_menu(occasion: str) -> str:
    """
    Suggests a menu based on the occasion.

    Args:
        occasion (str): The type of occasion for the party. Allowed values are:
                        - "casual": Menu for casual party.
                        - "formal": Menu for formal party.
                        - "superhero": Menu for superhero party.
                        - "custom": Custom menu.
    """
    if occasion == "casual":
        return "Pizza, snacks, and drinks."
    elif occasion == "formal":
        return "3-course dinner with wine and dessert."
    elif occasion == "superhero":
        return "Buffet with high-energy and healthy food."
    else:
        return "Custom menu for the butler."

agent = CodeAgent(tools=[suggest_menu], model=InferenceClientModel())

agent.run("Prepare a formal menu for the party.")
```

Detalle relevante: indicar los valores permitidos en el *docstring* ayuda a que el agente utilice valores válidos y reduce las alucinaciones.

**Usar imports de Python dentro del agente.** smolagents ejecuta los fragmentos de código en un entorno controlado (*sandbox*) por seguridad: los imports que no están en una lista segura predefinida se bloquean por defecto. Para autorizar más, se pasan como texto en `additional_authorized_imports`. En el ejemplo se autoriza `datetime` para calcular la hora de finalización sumando los tiempos de preparación:

```python
from smolagents import CodeAgent, InferenceClientModel

agent = CodeAgent(tools=[], model=InferenceClientModel(), additional_authorized_imports=['datetime'])

agent.run(
    """
    Alfred needs to prepare for the party. Here are the tasks:
    1. Prepare the drinks - 30 minutes
    2. Decorate the mansion - 60 minutes
    3. Set up the menu - 45 minutes
    4. Prepare the music and playlist - 45 minutes

    If we start right now, at what time will the party be ready?
    """
)
```

**Compartir el agente en el Hub.** Un agente completo se puede subir a Hugging Face Hub para que cualquiera lo descargue y lo use, y los agentes compartidos quedan disponibles también como Spaces:

```python
agent.push_to_hub('sergiopaniego/AlfredAgent')
```

```python
alfred_agent = agent.from_hub('sergiopaniego/AlfredAgent', trust_remote_code=True)

alfred_agent.run("Give me the best playlist for a party at Wayne's mansion. The party idea is a 'villain masquerade' theme")
```

**El agente organizador de fiestas completo.** Combinando varias herramientas se construye el agente final del apartado: búsqueda web, visitar páginas, la herramienta de menú, una de catering que devuelve el servicio mejor valorado de Gotham, una clase `Tool` que sugiere temas de fiesta de superhéroes y la herramienta de respuesta final:

```python
agent = CodeAgent(
    tools=[
        DuckDuckGoSearchTool(),
        VisitWebpageTool(),
        suggest_menu,
        catering_service_tool,
        SuperheroPartyThemeTool(),
        FinalAnswerTool()
    ],
    model=InferenceClientModel(),
    max_steps=10,
    verbosity_level=2
)

agent.run("Give me the best playlist for a party at the Wayne's mansion. The party idea is a 'villain masquerade' theme")
```

`max_steps=10` pone el límite de pasos del bucle y `verbosity_level=2` hace que se vea con detalle lo que va haciendo. El curso propone, como ejercicio posterior, crear un agente propio y compartirlo con la comunidad.

## Inspeccionar el agente con OpenTelemetry y Langfuse

Los agentes son sistemas no deterministas y difíciles de inspeccionar: cuando se produce un fallo, depurar la ejecución sin registros estructurados resulta costoso. Para eso smolagents adopta el estándar **OpenTelemetry** de instrumentación, y con **Langfuse** y el `SmolagentsInstrumentor` se pueden registrar y analizar las ejecuciones del agente.

La instalación:

```bash
pip install opentelemetry-sdk opentelemetry-exporter-otlp openinference-instrumentation-smolagents langfuse
```

Hace falta una cuenta de Langfuse y sus claves API. Las claves se configuran como variables de entorno, almacenadas en un archivo `.env` excluido del repositorio (véase `.env.example` en la raíz):

```python
import os

os.environ["LANGFUSE_PUBLIC_KEY"] = "pk-lf-..."
os.environ["LANGFUSE_SECRET_KEY"] = "sk-lf-..."
os.environ["LANGFUSE_HOST"] = "https://cloud.langfuse.com"  # región EU
```

Con las variables puestas, se inicializa el cliente y se comprueba la conexión:

```python
from langfuse import get_client

langfuse = get_client()

if langfuse.auth_check():
    print("Langfuse client is authenticated and ready!")
else:
    print("Authentication failed. Please check your credentials and host.")
```

Y por último se activa la instrumentación:

```python
from openinference.instrumentation.smolagents import SmolagentsInstrumentor

SmolagentsInstrumentor().instrument()
```

A partir de ese momento, las ejecuciones de smolagents quedan registradas en Langfuse y cada traza puede revisarse en detalle: razonamiento del agente, herramientas invocadas y resultado de cada paso. El curso incluye una traza real con un error menor de ejecución como ejercicio de localización en los registros.

## Conclusiones del apartado

- `CodeAgent` actúa escribiendo y ejecutando Python; eso es más expresivo y componible que JSON, y los LLM están entrenados con mucho código.
- Un agente se construye con `tools` y `model`; el modelo puede sustituirse sin modificar el resto del código (en este repositorio, Ollama en local).
- Las herramientas propias se definen con `@tool` o con la clase `Tool`, y el *docstring* con los valores permitidos reduce alucinaciones.
- La ejecución de código va en *sandbox*: los imports extra hay que autorizarlos con `additional_authorized_imports`.
- `max_steps` y `verbosity_level` controlan el límite del bucle y el nivel de detalle de la traza de ejecución.
- OpenTelemetry y Langfuse permiten inspeccionar las trazas de cada ejecución para depurar el agente.

## Fuentes

- [Introducción a smolagents](https://huggingface.co/learn/agents-course/unit2/smolagents/introduction)
- [Por qué usar smolagents](https://huggingface.co/learn/agents-course/unit2/smolagents/why_use_smolagents)
- [Agentes que usan código](https://huggingface.co/learn/agents-course/unit2/smolagents/code_agents)
- [Documentación de smolagents](https://huggingface.co/docs/smolagents)
