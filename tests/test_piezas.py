"""Pruebas de las plantillas del módulo 5, con respuestas escritas a mano."""

from types import SimpleNamespace as N

import anthropic
import httpx2 as httpx  # el SDK usa httpx2 para construir sus respuestas
import pytest

from conftest import RAIZ, cargar

PLANTILLAS = RAIZ / "05-aplicacion" / "plantillas"
REQUEST = httpx.Request("POST", "https://api.anthropic.com/v1/messages")


class ClienteFalso:
    """Imita messages.create: devuelve o lanza, en orden, lo que se le indique."""

    def __init__(self, *respuestas):
        self.respuestas = list(respuestas)
        self.messages = self

    def with_options(self, **opciones):
        return self

    def create(self, **peticion):
        siguiente = self.respuestas.pop(0)
        if isinstance(siguiente, Exception):
            raise siguiente
        return siguiente


def texto_ok(texto):
    return N(stop_reason="end_turn", content=[N(type="text", text=texto)])


def test_cliente_robusto_devuelve_el_texto():
    cliente = cargar(PLANTILLAS / "cliente_robusto.py").ClienteRobusto(ClienteFalso(texto_ok("Sí")))
    assert cliente.contestar("chat", model="m", max_tokens=5, messages=[]) == "Sí"
    assert cliente.resumen() == {"ok": 1}


def test_cliente_robusto_responde_con_respaldo_si_no_hay_conexion():
    modulo = cargar(PLANTILLAS / "cliente_robusto.py")
    error = anthropic.APIConnectionError(request=REQUEST)
    cliente = modulo.ClienteRobusto(ClienteFalso(error))
    assert cliente.contestar("chat", model="m", max_tokens=5, messages=[]) == modulo.RESPALDO
    assert cliente.registro[0]["estado"] == "sin conexión"


def test_cliente_robusto_responde_con_respaldo_si_la_api_falla():
    modulo = cargar(PLANTILLAS / "cliente_robusto.py")
    error = anthropic.APIStatusError("saturada", response=httpx.Response(529, request=REQUEST),
                                     body=None)
    cliente = modulo.ClienteRobusto(ClienteFalso(error))
    assert cliente.contestar("chat", model="m", max_tokens=5, messages=[]) == modulo.RESPALDO
    assert cliente.resumen() == {"error 529": 1}


def test_cliente_robusto_no_usa_una_respuesta_cortada():
    modulo = cargar(PLANTILLAS / "cliente_robusto.py")
    cortada = N(stop_reason="max_tokens", content=[N(type="text", text="Abrimos los")])
    cliente = modulo.ClienteRobusto(ClienteFalso(cortada))
    assert cliente.contestar("chat", model="m", max_tokens=5, messages=[]) == modulo.RESPALDO


def test_evaluador_cuenta_criterios_y_repeticiones():
    modulo = cargar(PLANTILLAS / "evaluador.py")
    casos = [{"caso": "domingos", "mensaje": "¿Abrís los domingos?"}]
    resultados = modulo.evaluar(casos, lambda mensaje: "Sí", lambda caso, texto: [True, False],
                                repeticiones=2)
    assert len(resultados) == 2
    assert modulo.resumen(resultados) == {"respuestas": 2, "cumplidos": 2,
                                          "criterios": 4, "porcentaje": 50.0}
    assert "Total: 2 de 4 criterios (50.0 %)." in modulo.informe_markdown(resultados)


def test_evaluador_sin_criterios_no_divide_entre_cero():
    modulo = cargar(PLANTILLAS / "evaluador.py")
    assert modulo.resumen([])["porcentaje"] == 0.0


def test_asistente_guarda_el_historial_entre_turnos(tmp_path):
    modulo = cargar(PLANTILLAS / "asistente.py")
    longitudes = []

    def responder(historial):
        longitudes.append(len(historial))
        return f"respuesta {len(longitudes)}"

    asistente = modulo.Asistente(responder, tmp_path / "chat.json")
    assert asistente.turno("Hola") == "respuesta 1"
    assert asistente.turno("¿Y el envío?") == "respuesta 2"
    assert longitudes == [1, 3]
    assert [t["role"] for t in asistente.historial()] == ["user", "assistant", "user", "assistant"]

    asistente.reiniciar()
    assert asistente.historial() == []
