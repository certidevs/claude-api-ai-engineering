"""Práctica 2: qué ha hecho el asistente en una conversación.

Cuando una respuesta sale mal, lo primero es saber qué herramientas pidió Claude, con
qué datos y qué recibió. Todo eso está en el historial: cada bloque tool_use lleva un
id, y el tool_result que lo contesta lo repite en tool_use_id. Escribe la función que
los junta. El historial es una lista de diccionarios, así que no hace falta la API.

traza(historial) devuelve una lista con un diccionario por herramienta pedida, en el
orden en que se pidieron:
- "nombre": el nombre de la herramienta.
- "entrada": los argumentos que escribió Claude.
- "resultado": el texto del tool_result con el mismo id, o None si nadie lo contestó.
- "error": True si ese tool_result lleva is_error a True; False en los demás casos.

Dos detalles: el content de un mensaje puede ser un texto en lugar de una lista, y
los resultados pueden llegar en otro orden que las peticiones.

Ejecuta:

    uv run python 03-herramientas/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""


def traza(historial):
    """Devuelve un diccionario por herramienta pedida, con su resultado."""
    raise NotImplementedError("Pendiente: escribe traza() en practica_2.py")


def comprobar():
    historial = [
        {"role": "user", "content": "¿Dónde está el pedido 56128 y quedan botas del 42?"},
        {"role": "assistant", "content": [
            {"type": "text", "text": "Lo miro."},
            {"type": "tool_use", "id": "t1", "name": "consultar_pedido",
             "input": {"pedido_id": "56128"}},
            {"type": "tool_use", "id": "t2", "name": "consultar_existencias",
             "input": {"producto": "Botas Aneto", "talla": "42"}},
        ]},
        {"role": "user", "content": [
            {"type": "tool_result", "tool_use_id": "t2", "content": "Quedan 3"},
            {"type": "tool_result", "tool_use_id": "t1",
             "content": "El almacén no responde", "is_error": True},
        ]},
        {"role": "assistant", "content": [
            {"type": "tool_use", "id": "t3", "name": "consultar_pedido",
             "input": {"pedido_id": "56128"}},
        ]},
    ]

    pasos = traza(historial)
    assert [p["nombre"] for p in pasos] == [
        "consultar_pedido", "consultar_existencias", "consultar_pedido"], (
        "Un paso por herramienta, en el orden en que se pidieron")
    assert pasos[0] == {"nombre": "consultar_pedido", "entrada": {"pedido_id": "56128"},
                        "resultado": "El almacén no responde", "error": True}, (
        "El resultado se busca por su id, no por su posición")
    assert pasos[1]["resultado"] == "Quedan 3" and pasos[1]["error"] is False
    assert pasos[2]["resultado"] is None and pasos[2]["error"] is False, (
        "La última petición se quedó sin contestar")
    assert traza([{"role": "user", "content": "Hola"}]) == [], "Sin herramientas, lista vacía"


if __name__ == "__main__":
    comprobar()
    print("Todas las comprobaciones pasan.")
