import math
import os
from typing import Optional, Tuple

from PIL import Image
from smolagents import CodeAgent, DuckDuckGoSearchTool, LiteLLMModel, VisitWebpageTool, tool


@tool
def calculate_cargo_travel_time(
    origin_coords: Tuple[float, float],
    destination_coords: Tuple[float, float],
    cruising_speed_kmh: Optional[float] = 750.0,
) -> float:
    """
    Calculate the travel time for a cargo plane between two points on Earth
    using great-circle distance.

    Args:
        origin_coords: Tuple of (latitude, longitude) for the starting point
        destination_coords: Tuple of (latitude, longitude) for the destination
        cruising_speed_kmh: Optional cruising speed in km/h (defaults to 750 km/h)

    Returns:
        float: The estimated travel time in hours
    """

    def to_radians(degrees: float) -> float:
        return degrees * (math.pi / 180)

    lat1, lon1 = map(to_radians, origin_coords)
    lat2, lon2 = map(to_radians, destination_coords)
    dlon = lon2 - lon1
    dlat = lat2 - lat1
    a = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    distance = 6371.0 * 2 * math.asin(math.sqrt(a))
    return round((distance * 1.1 / cruising_speed_kmh) + 1.0, 2)


model = LiteLLMModel(
    model_id="ollama_chat/qwen3:8b",
    api_base="http://localhost:11434",
    num_ctx=8192,
    temperature=0.5,
)

web_agent = CodeAgent(
    model=model,
    tools=[
        DuckDuckGoSearchTool(),
        VisitWebpageTool(),
        calculate_cargo_travel_time,
    ],
    name="web_search_agent",
    description=(
        "Runs web searches for you. Give it your query as an argument and it will "
        "return the search results with the information you need, including "
        "coordinates of places when asked."
    ),
    verbosity_level=1,
    max_steps=10,
    additional_authorized_imports=["pandas", "pandas.*", "numpy", "numpy.*", "json"],
)

def check_reasoning_and_plot(final_answer, agent_memory=None, agent=None):  # smolagents actual pasa agent=; antes agent_memory
    if agent_memory is None and agent is not None:
        agent_memory = agent.memory
    multimodal_model = LiteLLMModel(
        model_id="ollama_chat/qwen2.5vl:7b",
        api_base="http://localhost:11434",
        num_ctx=8192,
        flatten_messages_as_text=False,  # sin esto no acepta imágenes
    )
    filepath = "saved_map.png"
    assert os.path.exists(filepath), "Make sure to save the plot under saved_map.png!"
    image = Image.open(filepath)
    # Ojo: agent_memory.get_succinct_steps() entra en recursión infinita cuando
    # un paso guarda la figura de plotly; se resume solo el nº de pasos.
    n_steps = len(getattr(agent_memory, "steps", []) or [])
    prompt = (
        f"The agent finished in {n_steps} steps. Here is the plot that was made. "
        "Please check that the reasoning process and plot are correct: do they "
        "correctly answer the given task? "
        "First list reasons why yes/no, then write your final decision: PASS in "
        "caps lock if it is satisfactory, FAIL if it is not. "
        "Don't be harsh: if the plot mostly solves the task, it should pass. "
        "To pass, a plot should be made using px.scatter_map and not any other "
        "method (scatter_map looks nicer)."
    )
    messages = [
        {
            "role": "user",
            "content": [
                {"type": "text", "text": prompt},
                {"type": "image", "image": image},
            ],
        }
    ]
    output = multimodal_model(messages).content
    print(output)
    if "FAIL" in output:
        raise Exception(output)
    return True

manager_agent = CodeAgent(
    model=model,
    tools=[calculate_cargo_travel_time],
    managed_agents=[web_agent],
    additional_authorized_imports=[
        "geopandas",
        "geopandas.*",
        "plotly",
        "plotly.*",
        "shapely",
        "shapely.*",
        "json",
        "pandas",
        "pandas.*",
        "numpy",
        "numpy.*",
        "matplotlib",
        "matplotlib.*",
        "kaleido",
    ],
    planning_interval=5,
    verbosity_level=2,
    final_answer_checks=[check_reasoning_and_plot],
    max_steps=15,
)

manager_agent.visualize()

result = manager_agent.run(
    """
    Find all Batman filming locations in the world, calculate the time to transfer
    via cargo plane to here (we're in Gotham, 40.7128° N, 74.0060° W).
    Also represent some supercar factories with the same cargo plane transfer time.
    You need at least 6 points in total.
    Represent this as a spatial map of the world, with the locations represented as
    scatter points with a color that depends on the travel time, and save it to
    saved_map.png!

    Here is how to plot and return a map:
    import plotly.express as px
    fig = px.scatter_map(df, lat="lat", lon="lon", color="travel_time",
                         hover_name="location", zoom=1)
    fig.show()
    fig.write_image("saved_map.png")
    final_answer(fig)

    Never try to process strings using code: when you have a string to read,
    just print it and you'll see it.
    """
)
print(result)

# La figura queda guardada en el estado del manager:
# fig = manager_agent.python_executor.state["fig"]
