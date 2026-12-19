"""Una API de mentira, para probar fallos sin esperar a que ocurran."""
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


def texto(contenido="Sí, abrimos los domingos de 10 a 14 h."):
    return 200, {
        "id": "msg_1", "type": "message", "role": "assistant", "model": "claude-opus-5-5",
        "content": [{"type": "text", "text": contenido}],
        "stop_reason": "end_turn", "stop_details": None, "stop_sequence": None,
        "usage": {"input_tokens": 20, "output_tokens": 15},
    }


def rechazo(categoria="general_harms"):
    estado, cuerpo = texto()
    detalles = {"type": "refusal", "category": categoria, "explanation": None}
    cuerpo.update(content=[], stop_reason="refusal", stop_details=detalles)
    return estado, cuerpo


def fallo(estado, tipo):
    return estado, {"type": "error", "error": {"type": tipo, "message": "Fallo simulado"}}


def servir(*respuestas, segundos=0):
    """Da las respuestas por orden y repite la última. Devuelve la dirección."""
    cola = list(respuestas)
    inicio = time.perf_counter()

    class Api(BaseHTTPRequestHandler):
        def do_POST(self):
            self.rfile.read(int(self.headers["content-length"]))
            estado, cuerpo = cola.pop(0) if len(cola) > 1 else cola[0]
            print(f"  petición a los {time.perf_counter() - inicio:.1f} s: {estado}")
            time.sleep(segundos)
            datos = json.dumps(cuerpo).encode()
            try:
                self.send_response(estado)
                self.send_header("content-type", "application/json")
                self.send_header("content-length", str(len(datos)))
                self.send_header("request-id", "req_simulada")
                self.end_headers()
                self.wfile.write(datos)
            except OSError:
                pass  # el cliente se ha cansado de esperar

        def log_message(self, *argumentos):
            pass

    servidor = ThreadingHTTPServer(("127.0.0.1", 0), Api)
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{servidor.server_port}"
