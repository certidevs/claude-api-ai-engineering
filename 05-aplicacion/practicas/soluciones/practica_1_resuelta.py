"""Solución de la práctica 1 del módulo 5."""


def esperar_segundos(intento, base=0.5, maximo=8.0):
    """Segundos de espera antes del reintento número intento."""
    return min(maximo, base * 2 ** intento)


def decision(codigo):
    """Devuelve "reintentar", "corregir" o "avisar" según el código del error."""
    if codigo is None or codigo == 429 or 500 <= codigo <= 599:
        return "reintentar"
    if codigo in (400, 401, 403, 404, 422):
        return "corregir"
    return "avisar"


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
