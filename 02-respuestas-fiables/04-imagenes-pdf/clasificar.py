from typing import Literal

from anthropic import Anthropic
from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()

claude = Anthropic()

CRITERIOS = """Criterios de Brújula para clasificar un mensaje:

- envio: el paquete. Plazos, seguimiento, cambiar la dirección o la velocidad.
- devolucion: el cliente quiere devolver o cambiar algo, o anular un pedido.
- garantia: un producto que no funciona o se ha averiado, y sus dudas de garantía.
- producto: dudas de antes de comprar: tallas, para qué sirve, precio de grupo.
- cobro: el dinero. Importes, facturas, descuentos, cargos repetidos y pedidos
  que el cliente no reconoce.

Es urgencia alta cuando hay peligro, cuando se ha cobrado de más o cuando el
pedido lo ha usado otra persona, y cuando el cliente pide una respuesta en los
próximos siete días."""


class Ficha(BaseModel):
    categoria: Literal["envio", "devolucion", "garantia", "producto", "cobro"] = Field(
        description="Tipo de petición del cliente.")
    urgencia: Literal["alta", "normal"] = Field(
        description="Alta si hay peligro, dinero mal cobrado o una fecha próxima.")
    pedido_id: str | None = Field(
        description="Número de pedido, si el cliente lo escribe.")
    resumen: str


def clasificar(texto, criterios="", max_tokens=1000):
    respuesta = claude.messages.parse(
        model="claude-opus-5-5",
        max_tokens=max_tokens,
        messages=[{"role": "user", "content": f"{criterios}\nClasifica este mensaje:\n{texto}"}],
        output_format=Ficha,
    )
    return respuesta.parsed_output
