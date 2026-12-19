"""Práctica 2: cuándo compensa la caché.

La caché cobra más por escribir un prefijo que por enviarlo sin caché, y cobra
mucho menos por leerlo después. Las funciones reciben los factores como
parámetros, así que sirven con las cifras que tú tengas en la página de precios.
No hace falta la API.

1. coste_con_cache(normales, escritos, leidos, salida, precios): el coste en
   dólares de una petición, con precios en dólares por millón de tokens. precios
   es un diccionario con las claves entrada, escritura, lectura y salida.
2. peticiones_para_que_compense(tokens, precio, factor_escritura, factor_lectura):
   el menor número de peticiones seguidas con el mismo prefijo para el que la caché
   cuesta igual o menos que no usarla. Sin caché, cada petición cuesta tokens *
   precio. Con caché, la primera cuesta tokens * precio * factor_escritura, y cada
   una de las siguientes, tokens * precio * factor_lectura.

Ejecuta:

    uv run python 04-documentos-contexto/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""


def coste_con_cache(normales, escritos, leidos, salida, precios):
    """Coste en dólares de una petición con caché."""
    raise NotImplementedError("Pendiente: escribe coste_con_cache() en practica_2.py")


def peticiones_para_que_compense(tokens, precio, factor_escritura, factor_lectura):
    """El menor número de peticiones con el mismo prefijo para que la caché compense."""
    raise NotImplementedError(
        "Pendiente: escribe peticiones_para_que_compense() en practica_2.py")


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
