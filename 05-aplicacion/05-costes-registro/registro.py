"""Envuelve cada llamada a Claude y apunta lo que ha costado."""
import hashlib
import json
import time
from datetime import datetime
from pathlib import Path

REGISTRO = Path("registro.jsonl")
LIMITE_DIARIO = 5.0  # dólares

# Dólares por millón de tokens: entrada, escritos en caché, leídos de caché y salida
PRECIOS = {
    "claude-opus-5-5": (4, 5, 0.20, 20),
    "claude-haiku-5-5": (0.10, 0.125, 0.01, 0.50),
}


def coste(fila):
    precios = PRECIOS[fila["modelo"]]
    tokens = (fila["entrada"], fila["escritos"], fila["leidos"], fila["salida"])
    return sum(t * p for t, p in zip(tokens, precios)) / 1_000_000


def gastado_hoy():
    if not REGISTRO.exists():
        return 0
    hoy = datetime.now().date().isoformat()
    lineas = REGISTRO.read_text(encoding="utf-8").splitlines()
    filas = [json.loads(linea) for linea in lineas]
    return sum(coste(fila) for fila in filas if fila["hora"].startswith(hoy))


def llamar(cliente, tarea, **peticion):
    if gastado_hoy() >= LIMITE_DIARIO:
        raise RuntimeError(f"Límite diario alcanzado: {LIMITE_DIARIO} $")
    inicio = time.perf_counter()
    respuesta = cliente.messages.create(**peticion)
    instrucciones = json.dumps(peticion.get("system", ""), ensure_ascii=False)
    uso = respuesta.usage
    fila = {
        "hora": datetime.now().isoformat(timespec="seconds"),
        "tarea": tarea,
        "modelo": peticion["model"],
        "entrada": uso.input_tokens,
        "escritos": uso.cache_creation_input_tokens or 0,
        "leidos": uso.cache_read_input_tokens or 0,
        "salida": uso.output_tokens,
        "segundos": round(time.perf_counter() - inicio, 1),
        "parada": respuesta.stop_reason,
        "version": hashlib.sha256(instrucciones.encode()).hexdigest()[:8],
        "peticion": respuesta._request_id,
    }
    with REGISTRO.open("a", encoding="utf-8") as fichero:
        fichero.write(json.dumps(fila, ensure_ascii=False) + "\n")
    return respuesta
