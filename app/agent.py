import os
from openai import OpenAI
from .k8s_controller import scale_deployment, get_pod_logs

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

functions = [
    {
        "name": "scale_deployment",
        "description": "Escala un deployment de Kubernetes.",
        "parameters": {
            "type": "object",
            "properties": {
                "name": {
                    "type": "string",
                    "description": "El nombre del deployment"
                },
                "replicas": {
                    "type": "integer",
                    "description": "La cantidad deseada de réplicas"
                }
            },
            "required": ["name", "replicas"]
        }
    },
    {
        "name": "get_pod_logs",
        "description": "Muestra los logs de un pod específico.",
        "parameters": {
            "type": "object",
            "properties": {
                "pod_name": {
                    "type": "string",
                    "description": "El nombre del pod del cual obtener los logs"
                }
            },
            "required": ["pod_name"]
        }
    }
]

# 🧭 Este es el mapeo clave
function_map = {
    "scale_deployment": scale_deployment,
    "get_pod_logs": get_pod_logs
}

def process_prompt(prompt: str):
    messages = [{"role": "user", "content": prompt}]

    response = client.chat.completions.create(
        model="gpt-4",
        messages=messages,
        functions=functions,
        function_call="auto"
    )

    choice = response.choices[0]

    if choice.finish_reason == "function_call":
        name = choice.message.function_call.name
        args = choice.message.function_call.arguments

        import json
        parsed_args = json.loads(args)

        if name in function_map:
            result = function_map[name](**parsed_args)
            return result
        else:
            return {"status": "error", "error": f"Función '{name}' no implementada"}

    return {"status": "ok", "response": choice.message.content}