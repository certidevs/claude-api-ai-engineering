"""Un cliente de Claude con tiempo límite, reintentos y registro de cada intento.

Cópialo a tu proyecto. Envuelve un cliente de Anthropic: si la API falla o la
respuesta se corta, devuelve un texto de respaldo en lugar de un error, y deja
una línea en el registro por cada llamada.

    from cliente_robusto import ClienteRobusto
    cliente = ClienteRobusto(Anthropic())
    texto = cliente.contestar("chat", model="claude-opus-5-5", max_tokens=1000,
                              messages=[{"role": "user", "content": "¿Abrís los domingos?"}])
"""

import time

import anthropic

RESPALDO = ("Ahora mismo no puedo contestarte. He pasado tu mensaje a una persona "
            "del equipo, que te escribirá en cuanto pueda.")


class ClienteRobusto:
    def __init__(self, cliente, reintentos=2, tiempo_limite=20.0, respaldo=RESPALDO):
        self._cliente = cliente.with_options(timeout=tiempo_limite, max_retries=reintentos)
        self._respaldo = respaldo
        self.registro = []

    def contestar(self, tarea, **peticion):
        """Devuelve el texto de la respuesta, o el texto de respaldo si algo falla."""
        inicio = time.perf_counter()
        try:
            respuesta = self._cliente.messages.create(**peticion)
        except anthropic.APIStatusError as error:
            return self._apunta(tarea, inicio, f"error {error.status_code}", self._respaldo)
        except anthropic.APIConnectionError:
            return self._apunta(tarea, inicio, "sin conexión", self._respaldo)
        if respuesta.stop_reason != "end_turn":
            motivo = f"parada {respuesta.stop_reason}"
            return self._apunta(tarea, inicio, motivo, self._respaldo)
        texto = "".join(b.text for b in respuesta.content if b.type == "text")
        return self._apunta(tarea, inicio, "ok", texto)

    def _apunta(self, tarea, inicio, estado, texto):
        self.registro.append({"tarea": tarea, "estado": estado,
                              "segundos": round(time.perf_counter() - inicio, 2)})
        return texto

    def resumen(self):
        """Cuántas llamadas hubo por estado."""
        cuenta = {}
        for linea in self.registro:
            cuenta[linea["estado"]] = cuenta.get(linea["estado"], 0) + 1
        return cuenta
