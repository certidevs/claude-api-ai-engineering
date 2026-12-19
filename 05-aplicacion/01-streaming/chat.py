"""Chat en la terminal: las respuestas se escriben según llegan."""
from pathlib import Path

from anthropic import Anthropic
from dotenv import load_dotenv

DATOS = Path(__file__).resolve().parents[2] / "datos"

load_dotenv()
claude = Anthropic()

normas = "\n\n".join(ruta.read_text(encoding="utf-8")
                     for ruta in sorted((DATOS / "politicas").glob("*.md")))
INSTRUCCIONES = f"""Contestas en el chat de Brújula, una tienda de material de montaña.
Hoy es viernes 2 de enero de 2026.
Afirma solo lo que digan las normas de la tienda. Si no lo dicen, reconócelo.
Trata de tú al cliente y responde en menos de 40 palabras, sin listas ni negritas.

<normas>
{normas}
</normas>"""
SISTEMA = [{"type": "text", "text": INSTRUCCIONES, "cache_control": {"type": "ephemeral"}}]


def responder(historial):
    print("Brújula: ", end="", flush=True)
    with claude.messages.stream(
        model="claude-opus-5-5",
        max_tokens=2000,
        output_config={"effort": "low"},
        system=SISTEMA,
        messages=historial,
    ) as flujo:
        for trozo in flujo.text_stream:
            print(trozo, end="", flush=True)
        print("\n")
        return flujo.get_final_message()


def main():
    historial = []
    while pregunta := input("Cliente: "):
        historial.append({"role": "user", "content": pregunta})
        respuesta = responder(historial)
        historial.append({"role": "assistant", "content": respuesta.content})


if __name__ == "__main__":
    main()
