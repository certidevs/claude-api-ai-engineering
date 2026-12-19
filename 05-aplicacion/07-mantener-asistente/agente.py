"""El asistente de Brújula: normas en caché, dos herramientas de consulta y el bucle."""
import json
from pathlib import Path

import tienda
from anthropic import Anthropic, beta_tool
from anthropic.lib.tools import ToolError
from dotenv import load_dotenv

DATOS = Path(__file__).resolve().parents[2] / "datos"

load_dotenv()
claude = Anthropic()
MODELO = "claude-opus-5-5"

normas = "\n\n".join(ruta.read_text(encoding="utf-8")
                     for ruta in sorted((DATOS / "politicas").glob("*.md")))


@beta_tool
def consultar_pedido(pedido_id: str) -> str:
    """Devuelve la fecha de compra, el estado, el total y los productos de un pedido.

    Úsala cuando el cliente pregunte por un pedido concreto y haya dado su número.

    Args:
        pedido_id: Número de pedido, cinco cifras. Por ejemplo: 56128
    """
    try:
        datos = tienda.consultar_pedido(pedido_id)
    except KeyError:
        raise ToolError(f"No existe el pedido {pedido_id}.") from None
    datos["fecha_compra"] = datos.pop("fecha")
    return json.dumps(datos, ensure_ascii=False)


@beta_tool
def consultar_existencias(producto: str, talla: str) -> str:
    """Devuelve cuántas unidades quedan en el almacén de un producto en una talla.

    Úsala antes de prometer un cambio de talla o de decir que algo está disponible.

    Args:
        producto: Nombre completo del catálogo. Por ejemplo: Botas Aneto
        talla: Una sola talla. Por ejemplo: 42
    """
    return json.dumps(tienda.consultar_existencias(producto, talla), ensure_ascii=False)


def contestar(mensaje, instrucciones, modelo=MODELO):
    """Devuelve la respuesta al cliente y las herramientas que ha usado."""
    runner = claude.beta.messages.tool_runner(
        model=modelo,
        max_tokens=3000,
        max_iterations=6,
        system=[{"type": "text",
                 "text": f"{instrucciones}\n\n<normas>\n{normas}\n</normas>",
                 "cache_control": {"type": "ephemeral"}}],
        tools=[consultar_pedido, consultar_existencias],
        messages=[{"role": "user", "content": mensaje}],
    )
    usadas = []
    for respuesta in runner:
        usadas += [b.name for b in respuesta.content if b.type == "tool_use"]
    return "".join(b.text for b in respuesta.content if b.type == "text"), usadas
