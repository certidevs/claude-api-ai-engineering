"""Solución de la práctica 2 del módulo 4."""


def coste_con_cache(normales, escritos, leidos, salida, precios):
    """Coste en dólares de una petición con caché."""
    total = (normales * precios["entrada"] + escritos * precios["escritura"]
             + leidos * precios["lectura"] + salida * precios["salida"])
    return round(total / 1_000_000, 6)


def peticiones_para_que_compense(tokens, precio, factor_escritura, factor_lectura):
    """El menor número de peticiones con el mismo prefijo para que la caché compense."""
    n = 1
    while True:
        con_cache = tokens * precio * (factor_escritura + factor_lectura * (n - 1))
        sin_cache = tokens * precio * n
        if con_cache <= sin_cache:
            return n
        n += 1


def comprobar():
    precios = {"entrada": 4, "escritura": 5, "lectura": 0.20, "salida": 20}
    coste = coste_con_cache(normales=1000, escritos=0, leidos=20000, salida=500,
                            precios=precios)
    assert coste == round((1000 * 4 + 20000 * 0.20 + 500 * 20) / 1_000_000, 6), (
        "coste_con_cache() suma cada tipo de token a su precio, por millón")
    assert coste_con_cache(0, 1000, 0, 0, precios) == 0.005, (
        "Los tokens escritos se cobran al precio de escritura")

    assert peticiones_para_que_compense(10000, 4, 1.25, 0.10) == 2, (
        "Con escritura a 1,25 y lectura a 0,10, la segunda petición ya compensa")
    assert peticiones_para_que_compense(10000, 4, 2.0, 0.5) == 3, (
        "Con escritura a 2 y lectura a 0,5, la tercera petición empata con no usar caché")
    assert peticiones_para_que_compense(10000, 4, 1.0, 1.0) == 1, (
        "Si leer cuesta lo mismo que enviar, la caché compensa desde la primera")


if __name__ == "__main__":
    comprobar()
    print("Todas las comprobaciones pasan.")
