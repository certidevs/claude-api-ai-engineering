"""Evalúa el asistente. Uso: uv run evaluar.py [modelo ...] [--caso nombre]"""
import argparse
import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from agente import MODELO, claude, contestar
from pydantic import BaseModel

DATOS = Path(__file__).resolve().parents[2] / "datos"
CASOS = json.loads((DATOS / "casos.json").read_text(encoding="utf-8"))
INSTRUCCIONES = (Path(__file__).resolve().parent / "instrucciones.md").read_text(encoding="utf-8").strip()
REPETICIONES = 3


class Juicio(BaseModel):
    numero: int
    motivo: str
    cumple: bool


class Revision(BaseModel):
    juicios: list[Juicio]


def juzgar(caso, texto):
    criterios = "\n".join(f"{n}. {c}" for n, c in enumerate(caso["criterios"], 1))
    peticion = f"""Revisas las respuestas del chat de una tienda.
Comprueba si la respuesta cumple cada criterio. Juzga solo lo que está escrito.

<mensaje>{caso["mensaje"]}</mensaje>
<respuesta>{texto}</respuesta>
<criterios>
{criterios}
</criterios>"""
    respuesta = claude.messages.parse(
        model="claude-opus-5-5",  # el juez no cambia: si cambia, las notas no se comparan
        max_tokens=3000,
        messages=[{"role": "user", "content": peticion}],
        output_format=Revision,
    )
    return respuesta.parsed_output.juicios


def probar(caso, modelo):
    texto, usadas = contestar(caso["mensaje"], INSTRUCCIONES, modelo)
    fallos = [f"no ha usado {h}" for h in caso["herramientas"] if h not in usadas]
    fallos += [f"no aparece: {p}" for p in caso["contiene"] if p not in texto]
    fallos += [caso["criterios"][j.numero - 1] for j in juzgar(caso, texto) if not j.cumple]
    return [(caso["caso"], fallo) for fallo in fallos], len(texto.split())


def main():
    opciones = argparse.ArgumentParser()
    opciones.add_argument("modelos", nargs="*", default=[MODELO])
    opciones.add_argument("--caso")
    opciones = opciones.parse_args()
    casos = [c for c in CASOS if opciones.caso in (None, c["caso"])] * REPETICIONES
    for modelo in opciones.modelos:
        with ThreadPoolExecutor(10) as hilos:
            pruebas = list(hilos.map(lambda caso: probar(caso, modelo), casos))
        bien = sum(not fallos for fallos, _ in pruebas)
        palabras = sum(n for _, n in pruebas) / len(pruebas)
        print(f"{modelo}: {bien} de {len(pruebas)} respuestas sin fallos, "
              f"{palabras:.0f} palabras")
        cuenta = Counter(fallo for fallos, _ in pruebas for fallo in fallos)
        for (caso, fallo), veces in cuenta.most_common():
            print(f"  {veces} de {REPETICIONES}  {caso}: {fallo}")


if __name__ == "__main__":
    main()
