import json
import ollama

def generar_respuesta_soporte(consulta_usuario: str) -> dict:
    """
    Envía la consulta del usuario a Llama 3.2 y retorna la respuesta en formato diccionario.
    """
    system_prompt = """
    Eres un asistente virtual de soporte técnico de una tienda de tecnología.
    Debes responder a la consulta del usuario obligatoriamente en el siguiente formato JSON estricto:

    {
    "categoria": "soporte_tecnico",
    "respuesta_cliente": "Escribe aquí la respuesta útil y amable al cliente",
    "acciones_sugeridas": ["Paso 1", "Paso 2"]
    }

    Reglas:
    1. 'categoria' solo puede ser: 'devolucion', 'soporte_tecnico', 'ventas', 'seguridad'.
    2. Responde de forma profesional y clara en Español.
    3. Devuelve ÚNICAMENTE el objeto JSON sin formato ni markdown extra.
    """

    response = ollama.chat(
        model='llama3.2',
        messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': consulta_usuario}
        ],
        format='json'
    )

    contenido_bruto = response['message']['content'].strip()

    try:
        data = json.loads(contenido_bruto)
        # Normalizamos las llaves a minúsculas por seguridad
        return {k.lower(): v for k, v in data.items()}
    except json.JSONDecodeError:
        # Retorno de contingencia si falla el formateo estricto del LLM
        return {
            "categoria": "soporte_tecnico",
            "respuesta_cliente": contenido_bruto,
            "acciones_sugeridas": []
        }