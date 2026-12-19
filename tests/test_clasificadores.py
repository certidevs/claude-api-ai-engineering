"""Los clasificadores de las lecciones devuelven una Ficha, con una respuesta falsa."""

from types import SimpleNamespace as N

import pytest

from conftest import RAIZ, cargar

CLASIFICADORES = sorted(RAIZ.glob("0*/*/clasificar.py"))


@pytest.mark.parametrize("ruta", CLASIFICADORES, ids=lambda r: str(r.relative_to(RAIZ)))
def test_devuelve_la_ficha_que_recibe_de_la_api(ruta):
    modulo = cargar(ruta)
    ficha = modulo.Ficha(categoria="cobro", urgencia="alta", pedido_id=None, resumen="Doble cargo")
    llamadas = []

    def parse(**peticion):
        llamadas.append(peticion)
        return N(parsed_output=ficha)

    modulo.claude.messages.parse = parse
    assert modulo.clasificar("Me han cobrado dos veces") == ficha
    assert llamadas[0]["output_format"] is modulo.Ficha
    assert "Me han cobrado dos veces" in llamadas[0]["messages"][0]["content"]
