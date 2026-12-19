"""El servidor simulado de la lección de errores responde como la API, sin salir del equipo."""

from anthropic import Anthropic

from conftest import RAIZ, cargar

SIMULADOR = cargar(RAIZ / "05-aplicacion" / "03-errores-reintentos" / "simulador.py")
PETICION = dict(model="claude-opus-5-5", max_tokens=50,
                messages=[{"role": "user", "content": "¿Abrís los domingos?"}])


def test_el_sdk_reintenta_un_529_y_recibe_la_respuesta():
    url = SIMULADOR.servir(SIMULADOR.fallo(529, "overloaded_error"), SIMULADOR.texto("Sí."))
    cliente = Anthropic(api_key="prueba", base_url=url, max_retries=2)
    respuesta = cliente.messages.create(**PETICION)
    assert respuesta.content[0].text == "Sí."


def test_un_rechazo_llega_como_respuesta_sin_texto():
    url = SIMULADOR.servir(SIMULADOR.rechazo())
    cliente = Anthropic(api_key="prueba", base_url=url, max_retries=0)
    respuesta = cliente.messages.create(**PETICION)
    assert respuesta.stop_reason == "refusal"
    assert respuesta.content == []
