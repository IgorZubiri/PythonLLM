from openai import OpenAI
from tools.tool_ficheros import leer_fichero_txt, guardar_fichero_txt
import json

MODELO = "llama3.1:8b"

RUTA_ENTRADA = "/home/zubiri/Escritorio/el_quijote.txt"
RUTA_SALIDA = "/home/zubiri/Escritorio/el_quijote_resumen.txt"

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "leer_fichero_txt",
            "description": "Lee el contenido de un fichero .txt dada su ruta.",
            "parameters": {
                "type": "object",
                "properties": {
                    "ruta": {
                        "type": "string",
                        "description": "Ruta absoluta al fichero .txt",
                    }
                },
                "required": ["ruta"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "guardar_fichero_txt",
            "description": "Guarda un texto en un fichero .txt en la ruta indicada.",
            "parameters": {
                "type": "object",
                "properties": {
                    "ruta": {
                        "type": "string",
                        "description": "Ruta absoluta donde guardar el fichero .txt",
                    },
                    "contenido": {
                        "type": "string",
                        "description": "Texto completo que se va a escribir en el fichero",
                    },
                },
                "required": ["ruta", "contenido"],
            },
        },
    },
]

FUNCIONES = {
    "leer_fichero_txt": leer_fichero_txt,
    "guardar_fichero_txt": guardar_fichero_txt,
}

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")


def ejecutar_turno(messages, tools):
    while True:
        response = client.chat.completions.create(
            model=MODELO,
            messages=messages,
            tools=tools,
        )
        erantzuna = response.choices[0].message

        if not erantzuna.tool_calls:
            messages.append({"role": "assistant", "content": erantzuna.content})
            return erantzuna.content

        messages.append(erantzuna)
        for tool_use in erantzuna.tool_calls:
            tool_name = tool_use.function.name
            tool_args = json.loads(tool_use.function.arguments)
            print(f"llm: Herramienta '{tool_name}' ejecutada ({list(tool_args.keys())})")
            emaitza = FUNCIONES[tool_name](**tool_args)
            messages.append({
                "role": "tool",
                "tool_call_id": tool_use.id,
                "content": str(emaitza),
            })


# FASE 1: Leer el fichero y resumir en castellano
messages = [
    {
        "role": "system",
        "content": (
            "Eres un asistente preciso. Basa tus respuestas estrictamente en el "
            "contenido real que devuelvan las herramientas. Nunca inventes información."
        ),
    },
    {
        "role": "user",
        "content": (
            f"Lee el fichero '{RUTA_ENTRADA}' usando leer_fichero_txt y redacta un "
            "resumen detallado en 5 puntos sobre los hechos y personajes que aparecen en ese fragmento."
        ),
    },
]

resumen_es = ejecutar_turno(messages, [TOOLS[0]])
print(f"\n--- RESUMEN EN CASTELLANO ---\n{resumen_es}\n")

# FASE 2: Traducir el resumen a euskera natural con gemma3:12b
resp_eu = client.chat.completions.create(
    model=MODELO,
    messages=[
        {
            "role": "system",
            "content": (
                "Itzultzaile profesionala zara. Itzuli erabiltzaileak emandako laburpena "
                "euskara batu natural eta zuzenera. Eman itzulpena soilik, azalpen gehigarririk gabe."
            ),
        },
        {
            "role": "user",
            "content": resumen_es,
        },
    ],
)

resumen_eu = resp_eu.choices[0].message.content
print(f"--- LABURPENA EUSKARAZ ---\n{resumen_eu}\n")

# FASE 3: Guardar el resumen en euskera usando la tool guardar_fichero_txt
messages_guardar = [
    {
        "role": "system",
        "content": "Usa la herramienta guardar_fichero_txt para guardar exactamente el texto que te indique el usuario.",
    },
    {
        "role": "user",
        "content": (
            f"Guarda exactamente este texto en '{RUTA_SALIDA}' usando guardar_fichero_txt:\n\n"
            f"{resumen_eu}"
        ),
    },
]

confirmacion = ejecutar_turno(messages_guardar, [TOOLS[1]])
print(f"llm: {confirmacion}")
