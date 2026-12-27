from io import BytesIO

import requests
from PIL import Image

image_urls = [
    "https://upload.wikimedia.org/wikipedia/commons/e/e8/The_Joker_at_Wax_Museum_Plus.jpg",  # Joker image
    "https://upload.wikimedia.org/wikipedia/en/9/98/Joker_%28DC_Comics_character%29.jpg",  # Joker image
]

images = []

for url in image_urls:
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36"
    }
    response = requests.get(url, headers=headers, timeout=30)
    response.raise_for_status()
    image = Image.open(BytesIO(response.content)).convert("RGB")
    image.thumbnail((768, 768))  # más pequeña = menos tokens por paso en local
    images.append(image)

print(f"Imágenes cargadas: {len(images)}")

from smolagents import CodeAgent, LiteLLMModel

model = LiteLLMModel(
    model_id="ollama_chat/qwen2.5vl:7b",
    api_base="http://localhost:11434",
    num_ctx=16384,  # las imágenes se reenvían cada paso: con 8192 se desborda
    temperature=0.5,
    flatten_messages_as_text=False,  # sin esto no acepta imágenes
)

agent = CodeAgent(
    tools=[],
    model=model,
    max_steps=20,
    verbosity_level=2,
    additional_authorized_imports=["json", "PIL", "PIL.*"],
)

response = agent.run(
    """
    Describe the costume and makeup that the comic character in these photos is wearing and return the description.
    Tell me if the guest is The Joker or Wonder Woman.
    Answer in a single step using final_answer with your description.
    """,
    images=images,
)
print(response)
