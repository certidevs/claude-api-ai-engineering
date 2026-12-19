"""Los ficheros .py de las lecciones se pueden importar sin errores.

Los que llaman a la API al importarse solo crean el cliente: no hacen peticiones.
"""

import pytest

from conftest import RAIZ, cargar

MODULOS = sorted(p for p in RAIZ.glob("0*/*/*.py"))


def test_hay_modulos_de_lecciones():
    assert len(MODULOS) >= 12


@pytest.mark.parametrize("ruta", MODULOS, ids=lambda r: str(r.relative_to(RAIZ)))
def test_se_importa(ruta):
    cargar(ruta)
