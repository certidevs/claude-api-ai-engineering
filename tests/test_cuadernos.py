"""Los cuadernos de las lecciones compilan y se entregan sin salidas.

Los cuadernos llaman a la API, así que no se ejecutan aquí: se comprueba que su
código es Python válido, incluido el await de nivel superior de algunas celdas.
"""

import ast

import nbformat
import pytest

from conftest import RAIZ

CUADERNOS = sorted(RAIZ.glob("0*/*/*.ipynb"))


def test_hay_23_cuadernos():
    assert len(CUADERNOS) == 23


@pytest.mark.parametrize("ruta", CUADERNOS, ids=lambda r: str(r.relative_to(RAIZ)))
def test_codigo_compila(ruta):
    cuaderno = nbformat.read(ruta, as_version=4)
    for indice, celda in enumerate(cuaderno.cells):
        if celda.cell_type != "code":
            continue
        codigo = "\n".join(linea for linea in celda.source.splitlines()
                           if not linea.lstrip().startswith(("%", "!")))
        compile(codigo, f"{ruta.name}[{indice}]", "exec",
                flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)


@pytest.mark.parametrize("ruta", CUADERNOS, ids=lambda r: str(r.relative_to(RAIZ)))
def test_sin_salidas(ruta):
    cuaderno = nbformat.read(ruta, as_version=4)
    for celda in cuaderno.cells:
        if celda.cell_type == "code":
            assert celda.outputs == [] and celda.execution_count is None, (
                f"{ruta.name} tiene salidas guardadas: bórralas antes de entregar")
