# Chuleta de respuestas fiables

## Pydantic para describir la ficha

| Lo que escribes | Lo que obtienes |
|---|---|
| `categoria: Literal["envio", "cobro"]` | Solo esos valores; cualquier otro se rechaza |
| `pedido_id: str \| None` | Un texto o nada; Claude no tiene que inventarlo |
| `pedido_id: str` | Obligatorio: Claude escribirá algo, aunque sea vacío |
| `Field(description="...")` | La explicación que viaja con la petición |

## Las llamadas

| Quieres | Usa |
|---|---|
| Texto libre | `messages.create(...)` |
| Una ficha que encaje en una clase | `messages.parse(..., output_format=Ficha)` y `parsed_output` |
| Comprobar que la ficha no se ha cortado | `stop_reason` y `parsed_output is None` |

## Medir antes de fiarse

- Separa los mensajes en dos grupos antes de escribir los criterios: unos para escribirlos y otros para medir.
- Mide cada columna por separado: la categoría y la urgencia tienen consecuencias distintas.
- Para cada fallo, pregúntate si falta un dato en el mensaje, en los criterios o en la clase.
- Un ejemplo ayuda cuando una regla no basta, pero ocupa tokens en cada llamada.

## Elegir modelo

| Pregunta | Qué mirar |
|---|---|
| ¿Acierta lo mismo? | Aciertos sobre los mismos mensajes, no una impresión |
| ¿Cuánto cuesta? | Tokens de entrada y de salida, con los precios de la página oficial |
| ¿Cuánto tarda? | Segundos por petición, medidos con `time.perf_counter()` |
