# Chuleta de la aplicación

## Streaming

| Quieres | Usa |
|---|---|
| Respuesta entera de golpe | `messages.create(...)` |
| Texto según llega | `with messages.stream(...) as flujo:` y `flujo.text_stream` |
| La respuesta completa al final | `flujo.get_final_message()` |

## Asincronía

| Pieza | Para qué |
|---|---|
| `AsyncAnthropic` | Los mismos métodos, pero con `await` |
| `asyncio.gather(...)` | Lanzar varias peticiones y recoger los resultados en orden |
| `asyncio.Semaphore(n)` | Tope de peticiones a la vez |
| `asyncio.run(main())` | Arrancar la asincronía desde un `.py` (en un cuaderno, `await` basta) |

## Errores

| Clase | Código | Qué haces |
|---|---|---|
| `RateLimitError` | 429 | Reintentar, pedir menos a la vez |
| `OverloadedError` | 529 | Reintentar; si sigue, respaldo |
| `InternalServerError` | 500 y siguientes | Igual |
| `APITimeoutError` | sin código | Reintentar y revisar `timeout` |
| `BadRequestError`, `AuthenticationError`, `NotFoundError` | 400, 401, 404 | Corregir tu código o tu configuración |

`timeout` vale para cada intento. `max_retries` cuenta los reintentos, sin la primera petición.

## Lotes

| Quieres | Cómo |
|---|---|
| Enviar | `messages.batches.create(requests=[...])` con un `custom_id` por petición |
| Esperar | `messages.batches.retrieve(id).processing_status == "ended"` |
| Recoger | `messages.batches.results(id)`: llegan en cualquier orden |

## Costes y evaluación

| Qué | Dónde |
|---|---|
| Tokens por llamada | `response.usage` |
| Gasto por tarea | Un registro con la tarea, los tokens y el coste de cada llamada |
| Calidad | Casos con criterios: primero código, después un juez con sí o no por criterio |
| Cambios | Una versión de instrucciones por fichero, con su fecha en Git |
