"""Cada práctica tiene un enunciado que falla con un mensaje claro y una solución que pasa."""

import pytest

from conftest import RAIZ, cargar

PRACTICAS = sorted(RAIZ.glob("0*/practicas/practica_*.py"))


def test_hay_dos_practicas_por_modulo():
    assert len(PRACTICAS) == 10


@pytest.mark.parametrize("ruta", PRACTICAS, ids=lambda r: str(r.relative_to(RAIZ)))
def test_enunciado_falla_con_mensaje_claro(ruta):
    modulo = cargar(ruta)
    with pytest.raises(NotImplementedError, match="Pendiente"):
        modulo.comprobar()


@pytest.mark.parametrize("ruta", PRACTICAS, ids=lambda r: str(r.relative_to(RAIZ)))
def test_solucion_pasa(ruta):
    solucion = ruta.parent / "soluciones" / f"{ruta.stem}_resuelta.py"
    assert solucion.exists(), f"Falta la solución: {solucion.name}"
    cargar(solucion).comprobar()
