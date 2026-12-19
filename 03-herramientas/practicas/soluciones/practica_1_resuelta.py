"""Solución de la práctica 1 del módulo 3."""

TIPOS_JSON = {str: "string", int: "integer", float: "number", bool: "boolean"}


def esquema(nombre, descripcion, parametros):
    """La herramienta en el formato de la API, con su input_schema."""
    propiedades = {
        clave: {"type": TIPOS_JSON[tipo], "description": texto}
        for clave, (tipo, texto, _) in parametros.items()
    }
    obligatorios = [clave for clave, (_, _, obligatorio) in parametros.items() if obligatorio]
    return {
        "name": nombre,
        "description": descripcion,
        "input_schema": {"type": "object", "properties": propiedades, "required": obligatorios},
    }


def _cumple(valor, tipo_json):
    if tipo_json == "string":
        return isinstance(valor, str)
    if tipo_json == "boolean":
        return isinstance(valor, bool)
    if tipo_json == "integer":
        return isinstance(valor, int) and not isinstance(valor, bool)
    return isinstance(valor, (int, float)) and not isinstance(valor, bool)


def valida_entrada(herramienta, entrada):
    """Lista de problemas de la entrada; vacía si está bien."""
    esquema_entrada = herramienta["input_schema"]
    propiedades = esquema_entrada["properties"]
    problemas = [f"Falta {clave}" for clave in esquema_entrada["required"]
                 if clave not in entrada]
    for clave, valor in entrada.items():
        if clave not in propiedades:
            problemas.append(f"Parámetro desconocido: {clave}")
        elif not _cumple(valor, propiedades[clave]["type"]):
            problemas.append(f"{clave} debe ser {propiedades[clave]['type']}")
    return problemas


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
