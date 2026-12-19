"""Práctica 2: un historial de conversación que siempre sea válido.

La API exige que los turnos alternen entre "user" y "assistant" y que la
conversación termine con un mensaje del cliente, para que Claude conteste. Escribe
tres funciones que cumplan esas reglas sin modificar la lista que reciben.

1. añadir_turno(historial, rol, contenido): devuelve una lista nueva con el turno
   añadido. Lanza ValueError si el rol no es "user" ni "assistant", o si el último
   turno tiene el mismo rol (no alternan).
2. termina_con_cliente(historial): True si el último turno es de "user".
3. recortar(historial, max_turnos): devuelve los últimos max_turnos turnos. Si el
   primero que queda es de "assistant", lo quita, porque la conversación tiene que
   empezar con el cliente.

Ejecuta:

    uv run python 01-primera-integracion/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""


def añadir_turno(historial, rol, contenido):
    """Devuelve una lista nueva con el turno añadido, si las reglas lo permiten."""
    raise NotImplementedError("Pendiente: escribe añadir_turno() en practica_2.py")


def termina_con_cliente(historial):
    """True si el último turno es del cliente ("user")."""
    raise NotImplementedError("Pendiente: escribe termina_con_cliente() en practica_2.py")


def recortar(historial, max_turnos):
    """Los últimos max_turnos turnos, sin empezar por una respuesta de Claude."""
    raise NotImplementedError("Pendiente: escribe recortar() en practica_2.py")


def comprobar():
    inicial = [{"role": "user", "content": "Hola"}]
    ampliado = añadir_turno(inicial, "assistant", "Hola, ¿en qué te ayudo?")
    assert len(inicial) == 1, "añadir_turno() no debe modificar la lista que recibe"
    assert [t["role"] for t in ampliado] == ["user", "assistant"]

    try:
        añadir_turno(ampliado, "assistant", "Otra vez")
    except ValueError:
        pass
    else:
        raise AssertionError("Dos turnos seguidos del mismo rol deben dar ValueError")
    try:
        añadir_turno(inicial, "sistema", "Hola")
    except ValueError:
        pass
    else:
        raise AssertionError("Un rol que no es 'user' ni 'assistant' debe dar ValueError")

    assert termina_con_cliente(ampliado) is False
    assert termina_con_cliente(añadir_turno(ampliado, "user", "¿Y el envío?")) is True

    largo = [{"role": "user" if n % 2 == 0 else "assistant", "content": str(n)}
             for n in range(10)]
    ultimos = recortar(largo, 4)
    assert [t["content"] for t in ultimos] == ["6", "7", "8", "9"], (
        "recortar(historial, 4) debe devolver los cuatro últimos turnos")
    ultimos = recortar(largo, 3)
    assert [t["role"] for t in ultimos] == ["user", "assistant"], (
        "Si el primer turno que queda es de 'assistant', recortar() debe quitarlo")
    assert recortar(largo, 0) == [], "Con max_turnos=0 no queda ningún turno"


if __name__ == "__main__":
    comprobar()
    print("Todas las comprobaciones pasan.")
