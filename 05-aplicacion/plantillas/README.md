# Piezas reutilizables

Tres ficheros independientes para copiar a tu proyecto. Solo dependen de `anthropic`.

| Fichero | Qué resuelve | Uso |
| --- | --- | --- |
| `cliente_robusto.py` | `ClienteRobusto`: tiempo límite, reintentos, texto de respaldo y un registro por llamada. `resumen()` cuenta las llamadas por estado. | `ClienteRobusto(Anthropic()).contestar(tarea, model=..., max_tokens=..., messages=...)` |
| `evaluador.py` | `evaluar`, `resumen` e `informe_markdown`: repite cada caso, juzga las respuestas y escribe un informe. | `evaluar(casos, responder, juzgar, repeticiones=3)` |
| `asistente.py` | `Asistente`: guarda el historial en un fichero JSON, con `turno` y `reiniciar`. | `Asistente(responder, Path("chat.json")).turno(mensaje)` |

Las pruebas de estas piezas están en `tests/test_piezas.py`. Usan clientes falsos y no llaman a la API.
