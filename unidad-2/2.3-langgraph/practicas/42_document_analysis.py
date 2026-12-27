import base64
import os
from typing import List, TypedDict, Annotated, Optional

from langchain_ollama import ChatOllama
from langchain_core.messages import AnyMessage, SystemMessage, HumanMessage
from langchain_core.tools import tool
from langgraph.graph.message import add_messages
from langgraph.graph import START, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition

# Modelos locales (en el curso, ambos eran ChatOpenAI(model="gpt-4o"))
llm = ChatOllama(model="qwen3:8b", temperature=0, num_ctx=8192, reasoning=False)
vision_llm = ChatOllama(model="qwen2.5vl:7b", temperature=0, num_ctx=8192)

class AgentState(TypedDict):
    # The document provided
    input_file: Optional[str]  # Contains file path (PDF/PNG)
    messages: Annotated[list[AnyMessage], add_messages]

@tool
def extract_text(img_path: str) -> str:
    """
    Extract text from an image file using a multimodal model.

    Master Wayne often leaves notes with his training regimen or meal plans.
    This allows me to properly analyze the contents.
    """
    try:
        # Read image and encode as base64
        with open(img_path, "rb") as image_file:
            image_bytes = image_file.read()
        image_base64 = base64.b64encode(image_bytes).decode("utf-8")

        # MIME type segun la extension (el curso asumia siempre PNG)
        ext = os.path.splitext(img_path)[1].lower()
        mime = "image/jpeg" if ext in (".jpg", ".jpeg") else "image/png"

        # Prepare the prompt including the base64 image data
        # Formato ChatOllama: image_url es el texto data:..., no un dict
        message = [
            HumanMessage(
                content=[
                    {
                        "type": "text",
                        "text": (
                            "Extract all the text from this image. "
                            "Return only the extracted text, no explanations."
                        ),
                    },
                    {
                        "type": "image_url",
                        "image_url": f"data:{mime};base64,{image_base64}",
                    },
                ]
            )
        ]

        # Call the vision-capable model (local qwen2.5vl:7b)
        response = vision_llm.invoke(message)
        return str(response.content).strip()

    except Exception as e:
        # A butler should handle errors gracefully
        error_msg = f"Error extracting text: {str(e)}"
        print(error_msg)
        return error_msg


@tool
def divide(a: int, b: int) -> float:
    """Divide a and b - for Master Wayne's occasional calculations."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


# Equip the butler with tools
tools = [
    divide,
    extract_text,
]

llm_with_tools = llm.bind_tools(tools)

def assistant(state: AgentState):
    # System message
    textual_description_of_tool = """
extract_text(img_path: str) -> str:
    Extract text from an image file using a multimodal model.

    Args:
        img_path: A local image file path (strings).

    Returns:
        A single string containing the concatenated text extracted from each image.

divide(a: int, b: int) -> float:
    Divide a and b
"""
    image = state["input_file"]
    sys_msg = SystemMessage(
        content=(
            "You are a helpful butler named Alfred that serves Mr. Wayne and Batman. "
            "You can analyse documents and run computations "
            f"with provided tools:\n{textual_description_of_tool} \n"
            f"You have access to some optional images. Currently the loaded image is: {image}\n"
            "If an image is loaded and the question is about the document, "
            "you MUST first call extract_text with that exact image path. "
            "Never invent the contents of a document you have not extracted."
        )
    )
    return {
        "messages": [llm_with_tools.invoke([sys_msg] + state["messages"])],
        "input_file": state["input_file"],
    }

# The graph
builder = StateGraph(AgentState)

# Define nodes: these do the work
builder.add_node("assistant", assistant)
builder.add_node("tools", ToolNode(tools))

# Define edges: these determine how the control flow moves
builder.add_edge(START, "assistant")
builder.add_conditional_edges(
    "assistant",
    # If the latest message requires a tool, route to tools
    # Otherwise, provide a direct response
    tools_condition,
)
builder.add_edge("tools", "assistant")

react_graph = builder.compile()

# Show the butler's thought process (texto Mermaid en vez de PNG)
print(react_graph.get_graph(xray=True).draw_mermaid())

# Example 1: Simple Calculations
messages = [HumanMessage(content="Divide 6790 by 5")]
messages = react_graph.invoke(
    {"messages": messages, "input_file": None},
    config={"recursion_limit": 10},
)

# Show the messages
for m in messages["messages"]:
    m.pretty_print()

# Example 2: Analyzing Master Wayne's Training Documents
image_path = "Batman_training_and_meals.png"

if os.path.exists(image_path):
    messages = [
        HumanMessage(
            content="According to the note provided by Mr. Wayne in the provided images. What's the list of items I should buy for the dinner menu?"
        )
    ]
    messages = react_graph.invoke(
        {"messages": messages, "input_file": image_path},
        config={"recursion_limit": 10},
    )

    # Show the messages
    for m in messages["messages"]:
        m.pretty_print()
else:
    print(
        f"No se encuentra {image_path} en esta carpeta. "
        "Guarda aqui una imagen con texto con ese nombre exacto "
        "(o cambia image_path por la ruta de tu imagen) y vuelve a ejecutar."
    )
