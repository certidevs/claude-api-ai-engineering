# Chuleta de la primera integración

## La llamada

| Parámetro | Qué indica | Ejemplo |
|---|---|---|
| `model` | Qué modelo contesta | `"claude-opus-5-5"` |
| `max_tokens` | Tope de tokens que puede generar. Es un corte, no una instrucción | `2000` |
| `messages` | La conversación. Cada turno tiene `role` (`user` o `assistant`) y `content` | `[{"role": "user", "content": "Hola"}]` |
| `system` | Las instrucciones: el papel, las reglas y los datos de la tienda | `"Contestas en el chat de Brújula."` |

## La respuesta

| Campo | Para qué sirve |
|---|---|
| `content` | Lista de bloques. Puede haber bloques `thinking` antes del `text` |
| `stop_reason` | Por qué ha parado: `end_turn`, `max_tokens`, `refusal`, `tool_use` |
| `usage` | Tokens de entrada (`input_tokens`) y de salida (`output_tokens`) |

## Los motivos de parada

| `stop_reason` | Qué haces |
|---|---|
| `end_turn` | Usar la respuesta |
| `max_tokens` | Repetir con un tope mayor |
| `tool_use` | Ejecutar la herramienta y devolver el resultado |
| `refusal` | Avisar a una persona antes de enviar nada |

## Reglas que no se olvidan

- Las normas van en `system`, nunca en el texto del cliente.
- Cada petición empieza de cero: el historial lo envías tú entero.
- Un bloque `thinking` no tiene `.text`: filtra por `bloque.type == "text"`.
- Lee `stop_reason` antes de enseñar una respuesta.
