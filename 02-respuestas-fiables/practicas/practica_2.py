"""Práctica 2: medir un clasificador con los mensajes que ya tienen etiqueta.

Tienes dos listas del mismo tamaño: lo que dijo el clasificador y lo que puso una
persona. Escribe tres funciones que resuman el resultado, sin pandas. Las
comprobaciones usan listas escritas a mano.

1. aciertos(predichas, reales): porcentaje de aciertos, redondeado a un decimal.
   Si las listas están vacías, devuelve 0.0.
2. confusiones(predichas, reales): un diccionario que cuenta cada pareja
   (real, predicha) en la que se han equivocado. Las parejas con aciertos no
   aparecen.
3. mas_confundida(conteo): la pareja con más fallos, o None si no hay ninguno.
   En caso de empate, gana la que aparece antes en el diccionario.

Ejecuta:

    uv run python 02-respuestas-fiables/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""


def aciertos(predichas, reales):
    """Porcentaje de aciertos, con un decimal."""
    raise NotImplementedError("Pendiente: escribe aciertos() en practica_2.py")


def confusiones(predichas, reales):
    """Cuenta las parejas (real, predicha) en las que se han equivocado."""
    raise NotImplementedError("Pendiente: escribe confusiones() en practica_2.py")


def mas_confundida(conteo):
    """La pareja con más fallos, o None si no hay ninguno."""
    raise NotImplementedError("Pendiente: escribe mas_confundida() en practica_2.py")


def comprobar():
    predichas = ["envio", "cobro", "envio", "garantia"]
    reales = ["envio", "envio", "cobro", "garantia"]
    assert aciertos(predichas, reales) == 50.0, "Dos aciertos de cuatro son el 50,0 %"
    assert aciertos([], []) == 0.0, "Sin mensajes, el porcentaje es 0.0"
    assert aciertos(["cobro"] * 3, ["cobro"] * 3) == 100.0

    conteo = confusiones(predichas, reales)
    assert conteo == {("envio", "cobro"): 1, ("cobro", "envio"): 1}, (
        "confusiones() debe contar solo las parejas en las que hubo fallo")

    assert mas_confundida(conteo) == ("envio", "cobro"), (
        "En empate, mas_confundida() debe devolver la pareja que aparece antes")
    assert mas_confundida({("cobro", "envio"): 3, ("envio", "cobro"): 1}) == ("cobro", "envio")
    assert mas_confundida({}) is None, "Sin fallos, mas_confundida() devuelve None"


if __name__ == "__main__":
    comprobar()
    print("Todas las comprobaciones pasan.")
