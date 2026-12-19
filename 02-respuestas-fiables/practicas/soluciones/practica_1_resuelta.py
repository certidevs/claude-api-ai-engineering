"""Solución de la práctica 1 del módulo 2."""

import json

CATEGORIAS = ("envio", "devolucion", "garantia", "producto", "cobro")
URGENCIAS = ("alta", "normal")
CLAVES = ("categoria", "urgencia", "pedido_id", "resumen")


def leer_ficha(texto_json):
    """La ficha como diccionario limpio, o None si el texto no es una ficha válida."""
    try:
        datos = json.loads(texto_json)
    except json.JSONDecodeError:
        return None
    if not isinstance(datos, dict) or any(clave not in datos for clave in CLAVES):
        return None
    ficha = {clave: datos[clave] for clave in CLAVES}
    if ficha["categoria"] not in CATEGORIAS or ficha["urgencia"] not in URGENCIAS:
        return None
    if ficha["pedido_id"] is not None and not isinstance(ficha["pedido_id"], str):
        return None
    if not isinstance(ficha["resumen"], str) or not ficha["resumen"].strip():
        return None
    return ficha


def urgentes(fichas):
    """Los resúmenes de las fichas con urgencia alta, en el orden en que llegaron."""
    return [ficha["resumen"] for ficha in fichas if ficha["urgencia"] == "alta"]


def comprobar():
    buena = '{"categoria": "cobro", "urgencia": "alta", "pedido_id": null, ' \
            '"resumen": "Cargo doble", "nota": "descartar"}'
    assert leer_ficha(buena) == {"categoria": "cobro", "urgencia": "alta",
                                 "pedido_id": None, "resumen": "Cargo doble"}, (
        "leer_ficha() debe devolver solo las cuatro claves de la ficha")
    assert leer_ficha("Hola, te cuento...") is None, "Un texto que no es JSON no es una ficha"
    assert leer_ficha('{"categoria": "reembolso", "urgencia": "alta", '
                      '"pedido_id": null, "resumen": "x"}') is None, (
        "Una categoría que no existe en la tienda no es válida")
    assert leer_ficha('{"categoria": "envio", "urgencia": "media", '
                      '"pedido_id": null, "resumen": "x"}') is None, (
        "La urgencia solo puede ser alta o normal")
    assert leer_ficha('{"categoria": "envio", "urgencia": "normal", '
                      '"resumen": "x"}') is None, "Falta la clave pedido_id"
    assert leer_ficha('{"categoria": "envio", "urgencia": "normal", '
                      '"pedido_id": null, "resumen": "   "}') is None, (
        "El resumen no puede estar vacío")
    assert leer_ficha('{"categoria": "envio", "urgencia": "normal", '
                      '"pedido_id": 56128, "resumen": "x"}') is None, (
        "pedido_id tiene que ser texto o null")

    fichas = [leer_ficha(buena), leer_ficha(
        '{"categoria": "envio", "urgencia": "normal", "pedido_id": null, "resumen": "Sin prisa"}'),
        leer_ficha('{"categoria": "garantia", "urgencia": "alta", "pedido_id": "56145", '
                   '"resumen": "Batería hinchada"}')]
    assert urgentes(fichas) == ["Cargo doble", "Batería hinchada"], (
        "urgentes() debe devolver los resúmenes de urgencia alta, en orden")
    assert urgentes([]) == []


if __name__ == "__main__":
    comprobar()
    print("Todas las comprobaciones pasan.")
