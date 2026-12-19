"""Práctica 1: describir una herramienta y comprobar sus argumentos.

Claude escribe los argumentos de una herramienta según su input_schema. Tu
programa también tiene que comprobarlos antes de ejecutar nada. Escribe dos
funciones. No hace falta la API.

1. esquema(nombre, descripcion, parametros): devuelve la herramienta en el formato
   de la API. parametros es un diccionario que va de nombre a una tupla
   (tipo, descripcion, obligatorio). El tipo es str, int, float o bool, y se
   escribe en el esquema como "string", "integer", "number" o "boolean".
   El apartado required lista los obligatorios en el mismo orden que parametros.
2. valida_entrada(herramienta, entrada): devuelve una lista de problemas, en este
   orden: primero los obligatorios que faltan, en su orden; después, por cada clave
   de la entrada, un parámetro desconocido o un tipo que no coincide. Si no hay
   problemas, devuelve una lista vacía. Un bool no es un int ni un number.

Mensajes: "Falta X", "X debe ser TIPO" (con el tipo de JSON) y "Parámetro
desconocido: X".

Ejecuta:

    uv run python 03-herramientas/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""


def esquema(nombre, descripcion, parametros):
    """La herramienta en el formato de la API, con su input_schema."""
    raise NotImplementedError("Pendiente: escribe esquema() en practica_1.py")


def valida_entrada(herramienta, entrada):
    """Lista de problemas de la entrada; vacía si está bien."""
    raise NotImplementedError("Pendiente: escribe valida_entrada() en practica_1.py")


HERRAMIENTA = {
    "name": "consultar_pedido",
    "description": "Devuelve la fecha y el estado de un pedido.",
    "input_schema": {
        "type": "object",
        "properties": {
            "pedido_id": {"type": "string", "description": "Número de pedido"},
            "lineas": {"type": "boolean", "description": "Incluir los productos"},
        },
        "required": ["pedido_id"],
    },
}


def comprobar():
    creada = esquema(
        "consultar_pedido", "Devuelve la fecha y el estado de un pedido.",
        {"pedido_id": (str, "Número de pedido", True),
         "lineas": (bool, "Incluir los productos", False)})
    assert creada == HERRAMIENTA, (
        "esquema() debe devolver el mismo diccionario que HERRAMIENTA")

    assert valida_entrada(HERRAMIENTA, {"pedido_id": "56128"}) == []
    assert valida_entrada(HERRAMIENTA, {"pedido_id": "56128", "lineas": True}) == []
    assert valida_entrada(HERRAMIENTA, {"lineas": True}) == ["Falta pedido_id"]
    assert valida_entrada(HERRAMIENTA, {"pedido_id": 56128}) == [
        "pedido_id debe ser string"], "Un número no es un texto"
    assert valida_entrada(HERRAMIENTA, {"pedido_id": "1", "lineas": "sí"}) == [
        "lineas debe ser boolean"]
    assert valida_entrada(HERRAMIENTA, {"pedido_id": "1", "x": 2}) == [
        "Parámetro desconocido: x"]
    assert valida_entrada(HERRAMIENTA, {"pedido_id": "1", "lineas": 1}) == [
        "lineas debe ser boolean"], "Un entero no es un booleano"


if __name__ == "__main__":
    comprobar()
    print("Todas las comprobaciones pasan.")
