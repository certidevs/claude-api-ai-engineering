"""Solución de la práctica 1 del módulo 1."""

from types import SimpleNamespace as N


def texto_de(respuesta):
    """Une el texto de los bloques de tipo "text" y descarta el resto."""
    return "".join(bloque.text for bloque in respuesta.content if bloque.type == "text")


def motivo(respuesta):
    """Devuelve el mensaje que corresponde al stop_reason de la respuesta."""
    if respuesta.stop_reason == "end_turn":
        return "Lista"
    if respuesta.stop_reason == "max_tokens":
        return "Cortada: sube el tope de tokens"
    if respuesta.stop_reason == "refusal":
        return "Rechazada: avisa a una persona"
    return f"Revisar: {respuesta.stop_reason}"


def coste(uso, precio_entrada, precio_salida):
    """Coste en dólares de un uso, con precios por millón de tokens."""
    total = uso.input_tokens * precio_entrada + uso.output_tokens * precio_salida
    return round(total / 1_000_000, 6)


def comprobar():
    pensada = N(content=[N(type="thinking", thinking="..."),
                         N(type="text", text="Sí, abrimos "),
                         N(type="text", text="los domingos.")])
    assert texto_de(pensada) == "Sí, abrimos los domingos.", (
        "texto_de() debe unir solo los bloques de tipo 'text', en orden")
    assert texto_de(N(content=[N(type="thinking", thinking="...")])) == "", (
        "Si no hay bloques de texto, texto_de() debe devolver una cadena vacía")

    assert motivo(N(stop_reason="end_turn")) == "Lista"
    assert motivo(N(stop_reason="max_tokens")) == "Cortada: sube el tope de tokens", (
        "Con max_tokens, motivo() debe pedir subir el tope")
    assert motivo(N(stop_reason="refusal")) == "Rechazada: avisa a una persona"
    assert motivo(N(stop_reason="tool_use")) == "Revisar: tool_use", (
        "Para cualquier otro stop_reason, motivo() debe empezar por 'Revisar: '")

    uso = N(input_tokens=1000, output_tokens=500)
    assert coste(uso, 4, 20) == 0.014, "coste() debe sumar entrada y salida por millón"
    assert coste(N(input_tokens=0, output_tokens=0), 4, 20) == 0.0


if __name__ == "__main__":
    comprobar()
    print("Todas las comprobaciones pasan.")
