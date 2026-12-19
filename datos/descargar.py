"""Descarga los datos de Brújula y los deja en la carpeta datos de este repositorio.

Uso, desde la raíz del repositorio:

    uv run python datos/descargar.py

Baja asistente.zip, lo descomprime y copia sus datos junto a este fichero. Si el
zip ya está descargado, no vuelve a bajarlo. Los datos no se suben a Git.
"""

import shutil
import sys
import tempfile
import urllib.request
import zipfile
from pathlib import Path

URL = "https://files.certidevs.com/downloads/1866af1a10f4225e/asistente.zip"
AQUI = Path(__file__).resolve().parent
ZIP = AQUI / "asistente.zip"
REQUERIDOS = [
    "mensajes.csv",
    "formulario.jsonl",
    "chat_largo.json",
    "casos.json",
    "registro_2025.jsonl",
    "pedidos.csv",
    "lineas_pedido.csv",
    "productos.csv",
    "existencias.csv",
    "politicas/devoluciones.md",
    "politicas/envios.md",
    "politicas/garantia.md",
    "politicas/calzado.md",
    "adjuntos/extracto-56135.pdf",
    "adjuntos/caja-56145.jpg",
    "buzon/buzon-1.mp3",
]


def descargar() -> None:
    if ZIP.exists():
        print(f"Ya está descargado: {ZIP.name}")
        return
    print("Descargando asistente.zip...")
    with urllib.request.urlopen(URL) as respuesta, ZIP.open("wb") as destino:
        shutil.copyfileobj(respuesta, destino)


def descomprimir() -> None:
    with tempfile.TemporaryDirectory() as temporal:
        with zipfile.ZipFile(ZIP) as archivo:
            archivo.extractall(temporal)
        origen = Path(temporal) / "asistente"
        if not (origen / "datos").is_dir():
            sys.exit("El zip no contiene la carpeta asistente/datos: revisa la descarga.")
        shutil.copytree(origen / "datos", AQUI, dirs_exist_ok=True)
        leeme = origen / "LEEME.txt"
        if leeme.exists():
            shutil.copyfile(leeme, AQUI / "LEEME.txt")


def comprobar() -> None:
    faltan = [nombre for nombre in REQUERIDOS if not (AQUI / nombre).exists()]
    if faltan:
        sys.exit("Faltan ficheros de datos: " + ", ".join(faltan))
    print(f"Listo: {len(REQUERIDOS)} ficheros comprobados en {AQUI.name}/")


if __name__ == "__main__":
    descargar()
    descomprimir()
    comprobar()
