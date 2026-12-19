# Chuleta de herramientas

## Describir una herramienta

| Campo | Qué le dice a Claude |
|---|---|
| `name` | Cómo se llama, para pedirla |
| `description` | Qué devuelve y cuándo conviene usarla |
| `input_schema` | Qué datos necesita, de qué tipo y cuáles son obligatorios |
| `strict` | Que los argumentos tengan exactamente la forma del esquema |

Con `@beta_tool`, el nombre, la descripción y el esquema salen de la función, de su docstring y de sus tipos.

## El bucle a mano

| Paso | Qué haces |
|---|---|
| 1 | Llamas a la API con `tools=` |
| 2 | Si `stop_reason == "tool_use"`, ejecutas cada `tool_use` |
| 3 | Añades la respuesta de Claude y un mensaje `user` con un `tool_result` por cada `tool_use` |
| 4 | Vuelves al paso 1 |

## Diseño

| Principio | Ejemplo |
|---|---|
| La descripción dice cuándo usarla | "Úsala cuando el cliente pregunte por un pedido concreto" |
| Los campos se nombran sin ambigüedad | `fecha_compra`, no `fecha` |
| Lo que el cliente no puede decidir lo fija tu código | `cliente` se pasa al crear la función, no es un parámetro |
| Lo que cambia algo se propone, no se ejecuta | Una propuesta que revisa una persona |

## Herramientas de servidor

| Herramienta | Quién la ejecuta | Coste además de los tokens |
|---|---|---|
| Búsqueda web | Anthropic | Por búsqueda |
| Ejecución de código | Anthropic, en un contenedor | Por tiempo de contenedor |
