"""Un esqueleto de asistente de chat: el historial se guarda en un fichero JSON.

Cópialo a tu proyecto. Tú decides cómo se contesta (responder, que recibe el
historial y devuelve el texto de la respuesta). Esta clase se encarga del historial:
añade el mensaje del cliente, guarda la respuesta y la deja en disco para la
siguiente vez.

    asistente = Asistente(responder, Path("chat.json"))
    print(asistente.turno("Hola, ¿abrís los domingos?"))
"""

import json
from pathlib import Path


class Asistente:
    def __init__(self, responder, fichero):
        self._responder = responder
        self._fichero = Path(fichero)

    def historial(self):
        """Los turnos guardados, o una lista vacía si es la primera vez."""
        if not self._fichero.exists():
            return []
        return json.loads(self._fichero.read_text(encoding="utf-8"))

    def turno(self, mensaje):
        """Contesta a un mensaje del cliente y guarda la conversación."""
        historial = self.historial()
        historial.append({"role": "user", "content": mensaje})
        texto = self._responder(historial)
        historial.append({"role": "assistant", "content": texto})
        self._fichero.write_text(json.dumps(historial, ensure_ascii=False, indent=2),
                                 encoding="utf-8")
        return texto

    def reiniciar(self):
        """Borra la conversación guardada."""
        if self._fichero.exists():
            self._fichero.unlink()
