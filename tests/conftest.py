"""Configuración común de las pruebas. Ninguna prueba llama a la API."""

import importlib.util
import os
import sys
from pathlib import Path

# Los módulos crean un cliente al importarse: con una clave falsa basta. Nunca se usa en red.
os.environ.setdefault("ANTHROPIC_API_KEY", "clave-de-prueba")

RAIZ = Path(__file__).resolve().parents[1]


def cargar(ruta):
    """Importa un fichero del repositorio con un nombre propio, para que no choquen
    los ficheros que se llaman igual en carpetas distintas (tienda.py, clasificar.py).

    Los ficheros importan a sus vecinos por nombre (`from tienda import ...`), así que
    la carpeta del fichero va primero en sys.path y los vecinos se vuelven a importar
    desde ella, aunque otra carpeta ya haya cargado uno con el mismo nombre."""
    ruta = Path(ruta)
    for vecino in ruta.parent.glob("*.py"):
        sys.modules.pop(vecino.stem, None)
    if str(ruta.parent) in sys.path:
        sys.path.remove(str(ruta.parent))
    sys.path.insert(0, str(ruta.parent))
    nombre = "_".join(ruta.relative_to(RAIZ).with_suffix("").parts)
    especificacion = importlib.util.spec_from_file_location(nombre, ruta)
    modulo = importlib.util.module_from_spec(especificacion)
    especificacion.loader.exec_module(modulo)
    return modulo
