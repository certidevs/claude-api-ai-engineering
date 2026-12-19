"""Solución de la práctica 2 del módulo 3."""


def traza(historial):
    """Devuelve un diccionario por herramienta pedida, con su resultado."""
    bloques = [b for m in historial if isinstance(m["content"], list) for b in m["content"]]
    resultados = {b["tool_use_id"]: b for b in bloques if b["type"] == "tool_result"}
    pasos = []
    for bloque in bloques:
        if bloque["type"] != "tool_use":
            continue
        contestado = resultados.get(bloque["id"], {})
        pasos.append({
            "nombre": bloque["name"],
            "entrada": bloque["input"],
            "resultado": contestado.get("content"),
            "error": contestado.get("is_error", False),
        })
    return pasos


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
