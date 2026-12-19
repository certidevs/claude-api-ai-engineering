"""Práctica 2: el gasto del registro, sin pandas.

Cada llamada del registro tiene su tarea, su modelo y sus tokens. Escribe dos
funciones que sumen el gasto por tarea y que digan si se ha pasado un límite. Los
precios son por millón de tokens y van en un diccionario: modelo -> (entrada,
escritos, leidos, salida). No hace falta la API.

1. coste_por_tarea(filas, precios): un diccionario tarea -> dólares, redondeado a
   seis decimales, en el orden en que aparecen las tareas por primera vez.
2. supera_limite(filas, precios, limite, tarea=None): True si el gasto total supera
   limite (estrictamente). Si se pasa tarea, solo cuenta las filas de esa tarea.

Ejecuta:

    uv run python 05-aplicacion/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""


def coste_por_tarea(filas, precios):
    """Dólares gastados por cada tarea."""
    raise NotImplementedError("Pendiente: escribe coste_por_tarea() en practica_2.py")


def supera_limite(filas, precios, limite, tarea=None):
    """True si el gasto total, o el de una tarea, supera el límite."""
    raise NotImplementedError("Pendiente: escribe supera_limite() en practica_2.py")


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
