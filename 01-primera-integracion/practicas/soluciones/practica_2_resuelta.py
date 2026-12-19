"""Solución de la práctica 2 del módulo 1."""

ROLES = ("user", "assistant")


def añadir_turno(historial, rol, contenido):
    """Devuelve una lista nueva con el turno añadido, si las reglas lo permiten."""
    if rol not in ROLES:
        raise ValueError(f"Rol no válido: {rol}")
    if historial and historial[-1]["role"] == rol:
        raise ValueError("Los turnos tienen que alternar entre cliente y asistente")
    return [*historial, {"role": rol, "content": contenido}]


def termina_con_cliente(historial):
    """True si el último turno es del cliente ("user")."""
    return bool(historial) and historial[-1]["role"] == "user"


def recortar(historial, max_turnos):
    """Los últimos max_turnos turnos, sin empezar por una respuesta de Claude."""
    if max_turnos <= 0:
        return []
    ultimos = historial[-max_turnos:]
    if ultimos and ultimos[0]["role"] == "assistant":
        ultimos = ultimos[1:]
    return ultimos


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
