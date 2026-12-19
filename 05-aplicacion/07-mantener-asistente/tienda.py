from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"

pedidos = pd.read_csv(DATOS / "pedidos.csv", dtype={"pedido_id": str}).set_index("pedido_id")
lineas = pd.read_csv(DATOS / "lineas_pedido.csv", dtype={"pedido_id": str})
existencias = pd.read_csv(DATOS / "existencias.csv", dtype={"talla": str})

INSTRUCCIONES = """Contestas en el chat de Brújula, una tienda de material de montaña.
Hoy es viernes 2 de enero de 2026.
Afirma solo lo que digan los datos de la tienda. Trata de tú al cliente y responde
en menos de 60 palabras, sin listas."""


def consultar_pedido(pedido_id):
    pedido = pedidos.loc[pedido_id]
    productos = lineas[lineas.pedido_id == pedido_id]
    return {
        "fecha": pedido.fecha,
        "estado": pedido.estado,
        "total": float(pedido.total),
        "productos": productos[["producto", "unidades"]].to_dict("records"),
    }


def consultar_existencias(producto, talla):
    fila = existencias[(existencias.producto == producto) & (existencias.talla == talla)]
    return {"producto": producto, "talla": talla, "unidades": int(fila.unidades.iloc[0])}


FUNCIONES = {
    "consultar_pedido": consultar_pedido,
    "consultar_existencias": consultar_existencias,
}

HERRAMIENTAS = [
    {
        "name": "consultar_pedido",
        "description": "Devuelve la fecha, el estado, el total y los productos de un pedido. "
        "Úsala cuando el cliente pregunte por un pedido concreto y haya dado su número.",
        "input_schema": {
            "type": "object",
            "properties": {
                "pedido_id": {
                    "type": "string",
                    "description": "Número de pedido, cinco cifras. Por ejemplo: 56128",
                }
            },
            "required": ["pedido_id"],
        },
    },
    {
        "name": "consultar_existencias",
        "description": "Devuelve cuántas unidades quedan en el almacén de un producto en una talla. "
        "Úsala antes de prometer un cambio de talla o de decir que algo está disponible.",
        "input_schema": {
            "type": "object",
            "properties": {
                "producto": {
                    "type": "string",
                    "description": "Nombre completo del catálogo. Por ejemplo: Botas Aneto",
                },
                "talla": {"type": "string", "description": "Una sola talla. Por ejemplo: 42"},
            },
            "required": ["producto", "talla"],
        },
    },
]
