"""Solución de la práctica 2 del módulo 2."""


def aciertos(predichas, reales):
    """Porcentaje de aciertos, con un decimal."""
    if not reales:
        return 0.0
    ok = sum(p == r for p, r in zip(predichas, reales))
    return round(100 * ok / len(reales), 1)


def confusiones(predichas, reales):
    """Cuenta las parejas (real, predicha) en las que se han equivocado."""
    conteo = {}
    for predicha, real in zip(predichas, reales):
        if predicha != real:
            pareja = (real, predicha)
            conteo[pareja] = conteo.get(pareja, 0) + 1
    return conteo


def mas_confundida(conteo):
    """La pareja con más fallos, o None si no hay ninguno."""
    if not conteo:
        return None
    return max(conteo, key=conteo.get)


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
