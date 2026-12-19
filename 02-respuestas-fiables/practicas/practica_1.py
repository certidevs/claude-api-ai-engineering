"""Práctica 1: aceptar solo las fichas que cumplen el contrato.

Un modelo puede devolver texto que no es JSON, o un JSON con un valor que no
existe en la tienda. Antes de usar una ficha, tu programa tiene que comprobarla.
Escribe dos funciones con las reglas de Brújula. No uses la API: las comprobaciones
trabajan con textos que has escrito a mano.

Las categorías son envio, devolucion, garantia, producto y cobro. La urgencia es
alta o normal. Cada ficha tiene estas cuatro claves: categoria, urgencia,
pedido_id (texto o null) y resumen (texto no vacío).

1. leer_ficha(texto_json): devuelve un diccionario con solo esas cuatro claves si
   el texto es JSON y la ficha es válida. Si no lo es, devuelve None. Las claves
   que sobren se descartan.
2. urgentes(fichas): el resumen de cada ficha de urgencia alta, en el mismo orden.

Ejecuta:

    uv run python 02-respuestas-fiables/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""


def leer_ficha(texto_json):
    """La ficha como diccionario limpio, o None si el texto no es una ficha válida."""
    raise NotImplementedError("Pendiente: escribe leer_ficha() en practica_1.py")


def urgentes(fichas):
    """Los resúmenes de las fichas con urgencia alta, en el orden en que llegaron."""
    raise NotImplementedError("Pendiente: escribe urgentes() en practica_1.py")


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
