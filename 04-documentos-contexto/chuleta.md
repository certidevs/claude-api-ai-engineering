# Chuleta de documentos y contexto

## Documentos con citas

| Campo | Qué contiene |
|---|---|
| `type: "document"` | El bloque que lleva el documento |
| `source` | `{"type": "text", "media_type": "text/plain", "data": ...}` |
| `title` | El nombre con el que aparecerá la cita |
| `citations: {"enabled": True}` | Activa las citas de ese documento |
| `cited_text`, `start_char_index`, `end_char_index` | La frase original y su posición en el documento |

Las citas y las salidas estructuradas no se pueden pedir en la misma petición.

## Caché de prompts

| Qué quieres | Cómo |
|---|---|
| Guardar hasta un punto | `cache_control` en el bloque que cierra el prefijo |
| Guardar toda la conversación | `cache_control` en la raíz de la petición |
| Ver si funciona | `cache_creation_input_tokens` y `cache_read_input_tokens` |
| Que la caché sirva | El prefijo tiene que ser idéntico: no pongas la hora ni un nombre al principio |

La caché se escribe con un sobrecoste y se lee a un precio mucho menor. Compensa cuando el mismo prefijo se repite dentro del tiempo que dura.

## Contexto largo

| Opción | Qué conserva | Qué cuesta |
|---|---|---|
| Enviarlo todo | Todo | Cada turno paga todo lo anterior |
| Quedarse con los últimos turnos | Lo reciente | Se pierde lo que se dijo al principio |
| Resumir los antiguos | Lo que el resumen recoge | Revisar el resumen |
| Compactación de la API | Lo que decide el modelo | Está en beta |
