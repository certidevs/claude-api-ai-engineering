"""Práctica 1: qué hacer con cada error.

Un fallo de la API se resuelve de tres formas: esperar y repetir, corregir tu código
o avisar a una persona. Escribe dos funciones con esas reglas. No hace falta la
API: los códigos son números que tú pasas.

1. esperar_segundos(intento, base=0.5, maximo=8.0): la espera antes del reintento
   número intento, empezando en 0. Se duplica en cada intento, sin pasar de maximo.
   Para intento 0 espera base; para 1, el doble; y así.
2. decision(codigo): qué hacer con un error según su código HTTP:
   - None (no hubo respuesta, por ejemplo por la red): "reintentar".
   - 429 o cualquier código de 500 a 599: "reintentar".
   - 400, 401, 403, 404 o 422: "corregir", porque el fallo está en tu código o en
     tu configuración.
   - cualquier otro: "avisar".

Ejecuta:

    uv run python 05-aplicacion/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""


def esperar_segundos(intento, base=0.5, maximo=8.0):
    """Segundos de espera antes del reintento número intento."""
    raise NotImplementedError("Pendiente: escribe esperar_segundos() en practica_1.py")


def decision(codigo):
    """Devuelve "reintentar", "corregir" o "avisar" según el código del error."""
    raise NotImplementedError("Pendiente: escribe decision() en practica_1.py")


def comprobar():
    assert esperar_segundos(0) == 0.5, "El primer reintento espera base"
    assert esperar_segundos(1) == 1.0, "Cada intento duplica la espera"
    assert esperar_segundos(2) == 2.0
    assert esperar_segundos(10) == 8.0, "La espera no pasa de maximo"
    assert esperar_segundos(1, base=2, maximo=3) == 3, "Con base 2, el intento 1 espera 4, sin pasar de 3"

    assert decision(None) == "reintentar", "Sin respuesta, se reintenta"
    assert decision(429) == "reintentar", "Un límite de peticiones se reintenta"
    assert decision(529) == "reintentar", "Una API saturada (529) se reintenta"
    assert decision(500) == "reintentar"
    assert decision(401) == "corregir", "Una clave que no vale se corrige en la configuración"
    assert decision(404) == "corregir", "Un modelo que no existe se corrige en el código"
    assert decision(402) == "avisar", "Cualquier otro caso avisa a una persona"


if __name__ == "__main__":
    comprobar()
    print("Todas las comprobaciones pasan.")
