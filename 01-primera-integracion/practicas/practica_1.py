"""Práctica 1: leer una respuesta de Claude sin sorpresas.

Cada respuesta llega en bloques, y su motivo de parada dice si está completa.
Escribe tres funciones que conviertan una respuesta en algo que tu programa
pueda usar. Los objetos de las comprobaciones son falsos: no llaman a la API.

1. texto_de(respuesta): une el texto de los bloques de tipo "text", en orden,
   y descarta los bloques de pensamiento.
2. motivo(respuesta): devuelve un mensaje según stop_reason:
   - "end_turn": "Lista"
   - "max_tokens": "Cortada: sube el tope de tokens"
   - "refusal": "Rechazada: avisa a una persona"
   - cualquier otro: "Revisar: " seguido del motivo.
3. coste(uso, precio_entrada, precio_salida): el coste en dólares de un uso,
   con precios por millón de tokens, redondeado a seis decimales.

Ejecuta:

    uv run python 01-primera-integracion/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

from types import SimpleNamespace as N


def texto_de(respuesta):
    """Une el texto de los bloques de tipo "text" y descarta el resto."""
    raise NotImplementedError("Pendiente: escribe texto_de() en practica_1.py")


def motivo(respuesta):
    """Devuelve el mensaje que corresponde al stop_reason de la respuesta."""
    raise NotImplementedError("Pendiente: escribe motivo() en practica_1.py")


def coste(uso, precio_entrada, precio_salida):
    """Coste en dólares de un uso, con precios por millón de tokens."""
    raise NotImplementedError("Pendiente: escribe coste() en practica_1.py")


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
