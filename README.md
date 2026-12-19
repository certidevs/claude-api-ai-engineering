# Código del curso de la API de Claude

Código, datos y prácticas del curso de la API de Claude con Python. Todo gira en torno a un asistente de atención al cliente de la tienda ficticia Brújula: responde a clientas, consulta pedidos, clasifica mensajes y se evalúa.

Itinerario del curso: https://certidevs.com/itinerarios/ai-engineering/

## Qué hay aquí

- Un cuaderno o script por lección, con el código completo y sin resultados guardados.
- Prácticas con enunciado, comprobaciones y solución.
- Piezas reutilizables: un cliente con reintentos y registro, un evaluador con informe y un esqueleto del asistente.
- Pruebas que no llaman a la API.

## Cómo empezar

1. Instala [uv](https://docs.astral.sh/uv/). uv instala el Python que el proyecto necesita.
2. Desde la raíz del repositorio, instala las dependencias y descarga los datos:

```bash
uv sync
uv run python datos/descargar.py
```

`datos/descargar.py` deja los datos de Brújula en `datos/`. Esa carpeta no se sube a Git.

3. Para las lecciones que llaman a la API, copia `.env.example` a `.env` y escribe tu clave en `ANTHROPIC_API_KEY`. El fichero `.env` está en `.gitignore`.
4. Abre los cuadernos con VS Code o Cursor, eligiendo el intérprete de `.venv`, o con `uv run --with jupyterlab jupyter lab`.

Cada cuaderno se ejecuta desde su propia carpeta y lee los datos de `../../datos/`.

## Módulos

| Módulo | Qué incluye |
| --- | --- |
| [1. La primera integración](01-primera-integracion/README.md) | Primera llamada, bloques y tokens, instrucciones de sistema y conversaciones con historial. |
| [2. Respuestas que tu código entiende](02-respuestas-fiables/README.md) | Salidas estructuradas, criterios y medida del acierto, elección de modelo, imágenes y PDF. |
| [3. Herramientas](03-herramientas/README.md) | Primera herramienta, bucle de herramientas, tool runner, diseño y permisos, y herramientas de servidor. |
| [4. Documentos y contexto](04-documentos-contexto/README.md) | Documentos con citas, caché de prompts y contexto largo. |
| [5. Una aplicación que aguanta](05-aplicacion/README.md) | Streaming, asincronía, errores y reintentos, lotes, registro de costes, evaluación y mantenimiento. |

## Prácticas

Cada módulo tiene dos prácticas en `practicas/` y sus soluciones en `practicas/soluciones/`. Por ejemplo:

```bash
uv run python 01-primera-integracion/practicas/practica_1.py
```

Las comprobaciones fallan hasta que escribas las funciones. Las soluciones pasan todas. Detalle en el README de cada módulo.

## Piezas reutilizables

En [05-aplicacion/plantillas/](05-aplicacion/plantillas/README.md) hay tres ficheros con código listo para copiar a tu proyecto: un cliente con reintentos, un evaluador y el esqueleto de un asistente.

## Coste de la API

Estas lecciones gastan saldo de tu cuenta. Las cifras son estimaciones de una ejecución completa con los precios que usan las lecciones. Los precios cambian: compáralos con la página de precios de la documentación antes de fiarte de ellas.

| Lección | Coste de la ejecución completa |
| --- | --- |
| `primera_llamada.ipynb` (01-primera-integracion/01-primera-llamada) | Un céntimo de dólar |
| `respuesta.ipynb` (01-primera-integracion/02-respuesta-por-dentro) | Unos 11 céntimos de dólar |
| `instrucciones.ipynb` (01-primera-integracion/03-instrucciones-sistema) | Unos 6 céntimos de dólar |
| `conversacion.ipynb` (01-primera-integracion/04-conversacion) | Unos 8 céntimos de dólar |
| `clasificar.ipynb` (02-respuestas-fiables/01-salidas-estructuradas) | Unos 11 céntimos de dólar |
| `medir.ipynb` (02-respuestas-fiables/02-ejemplos-criterios) | Unos 47 céntimos de dólar |
| `modelos.ipynb` (02-respuestas-fiables/03-elegir-modelo) | Unos 42 céntimos de dólar |
| `adjuntos.ipynb` (02-respuestas-fiables/04-imagenes-pdf) | Unos 4 céntimos de dólar |
| `herramientas.ipynb` (03-herramientas/01-primera-herramienta) | Un céntimo de dólar |
| `asistente.ipynb` (03-herramientas/02-bucle-herramientas) | Unos 6 céntimos de dólar |
| `runner.ipynb` (03-herramientas/03-tool-runner) | Unos 5 céntimos de dólar |
| `disenar.ipynb` (03-herramientas/04-disenar-herramientas) | Unos 48 céntimos de dólar |
| `servidor.ipynb` (03-herramientas/05-herramientas-servidor) | Unos 20 céntimos de dólar |
| `normas.ipynb` (04-documentos-contexto/01-documentos-citas) | Unos 27 céntimos de dólar |
| `cache.ipynb` (04-documentos-contexto/02-cache-prompts) | Unos 43 céntimos de dólar |
| `contexto.ipynb` (04-documentos-contexto/03-contexto-largo) | Unos 5 céntimos de dólar |
| `espera.ipynb` (05-aplicacion/01-streaming) | Unos 10 céntimos de dólar |
| `muchos.ipynb` (05-aplicacion/02-asincrono) | Unos 1,1 dólares |
| `fallos.ipynb` (05-aplicacion/03-errores-reintentos) | Unos 2 céntimos de dólar |
| `lotes.ipynb` (05-aplicacion/04-lotes) | Unos 12 céntimos de dólar |
| `gasto.ipynb` (05-aplicacion/05-costes-registro) | Menos de un céntimo de dólar |
| `evaluacion.ipynb` (05-aplicacion/06-evaluar-asistente) | Unos 2 dólares |
| `mantenimiento.ipynb` (05-aplicacion/07-mantener-asistente) | Unos 1,7 dólares |

La lección de errores usa un servidor simulado en tu equipo y solo hace unas pocas llamadas reales. Las lecciones que no aparecen en esta tabla no llaman a la API.

## Pruebas

```bash
uv sync --group comprobacion
uv run pytest -q
```

Las pruebas no llaman a la API: usan respuestas falsas y un servidor simulado. Comprueban que los cuadernos compilan, que los ficheros de las lecciones se importan, que las prácticas se corrigen bien y que las piezas funcionan. El flujo de integración continua de `.github/workflows/comprobar.yml` ejecuta los mismos pasos.

## Licencia

Código publicado con licencia MIT. Consulta el fichero [LICENSE](LICENSE).
