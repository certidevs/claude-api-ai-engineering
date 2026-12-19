"""Solución de la práctica 2 del módulo 5."""


def _coste_fila(fila, precios):
    entrada, escritos, leidos, salida = precios[fila["modelo"]]
    total = (fila["entrada"] * entrada + fila["escritos"] * escritos
             + fila["leidos"] * leidos + fila["salida"] * salida)
    return total / 1_000_000


def coste_por_tarea(filas, precios):
    """Dólares gastados por cada tarea."""
    gasto = {}
    for fila in filas:
        gasto[fila["tarea"]] = gasto.get(fila["tarea"], 0) + _coste_fila(fila, precios)
    return {tarea: round(dolares, 6) for tarea, dolares in gasto.items()}


def supera_limite(filas, precios, limite, tarea=None):
    """True si el gasto total, o el de una tarea, supera el límite."""
    elegidas = [f for f in filas if tarea is None or f["tarea"] == tarea]
    return sum(_coste_fila(f, precios) for f in elegidas) > limite


PRECIOS = {"grande": (1, 1, 1, 2), "pequeño": (0.5, 0, 0, 0)}
FILAS = [
    {"tarea": "chat", "modelo": "grande", "entrada": 1_000_000, "escritos": 0,
     "leidos": 0, "salida": 0},
    {"tarea": "chat", "modelo": "grande", "entrada": 0, "escritos": 0,
     "leidos": 0, "salida": 500_000},
    {"tarea": "clasificar", "modelo": "pequeño", "entrada": 2_000_000, "escritos": 0,
     "leidos": 0, "salida": 0},
]


def comprobar():
    assert coste_por_tarea(FILAS, PRECIOS) == {"chat": 2.0, "clasificar": 1.0}, (
        "coste_por_tarea() debe sumar cada tarea con sus tokens y sus precios")
    assert list(coste_por_tarea(FILAS[::-1], PRECIOS)) == ["clasificar", "chat"], (
        "Las tareas salen en el orden en que aparecen por primera vez")

    assert supera_limite(FILAS, PRECIOS, 2.5) is True, "El total es 3,0 y supera 2,5"
    assert supera_limite(FILAS, PRECIOS, 3.0) is False, "Superar es estrictamente mayor"
    assert supera_limite(FILAS, PRECIOS, 1.5, tarea="chat") is True
    assert supera_limite(FILAS, PRECIOS, 1.0, tarea="clasificar") is False, (
        "Con tarea='clasificar', el gasto es 1,0 y no supera 1,0")


if __name__ == "__main__":
    comprobar()
    print("Todas las comprobaciones pasan.")
