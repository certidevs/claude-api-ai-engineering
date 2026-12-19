"""Las herramientas de las lecciones funcionan con los datos reales, sin llamar a la API."""

import pytest

from conftest import RAIZ, cargar

TIENDA = RAIZ / "03-herramientas" / "03-tool-runner" / "tienda.py"


def test_consulta_un_pedido():
    tienda = cargar(TIENDA)
    pedido = tienda.consultar_pedido("56128")
    assert set(pedido) == {"fecha", "estado", "total", "productos"}
    assert isinstance(pedido["total"], float)


def test_pedido_inexistente_lanza_keyerror():
    with pytest.raises(KeyError):
        cargar(TIENDA).consultar_pedido("99999")


def test_consulta_existencias():
    unidades = cargar(TIENDA).consultar_existencias("Botas Aneto", "42")
    assert set(unidades) == {"producto", "talla", "unidades"}
    assert isinstance(unidades["unidades"], int)
