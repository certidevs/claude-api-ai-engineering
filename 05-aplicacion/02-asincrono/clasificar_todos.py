"""Clasifica todos los mensajes en paralelo, con un tope de peticiones a la vez."""
import asyncio
from pathlib import Path

import pandas as pd
from anthropic import AsyncAnthropic
from clasificar import CRITERIOS, Ficha
from dotenv import load_dotenv

DATOS = Path(__file__).resolve().parents[2] / "datos"

load_dotenv()
claude = AsyncAnthropic()


async def clasificar_async(texto, semaforo):
    async with semaforo:
        respuesta = await claude.messages.parse(
            model="claude-opus-5-5",
            max_tokens=1000,
            messages=[{"role": "user",
                       "content": f"{CRITERIOS}\nClasifica este mensaje:\n{texto}"}],
            output_format=Ficha,
        )
    return respuesta.parsed_output


async def main():
    mensajes = pd.read_csv(DATOS / "mensajes.csv", keep_default_na=False)
    semaforo = asyncio.Semaphore(10)
    fichas = await asyncio.gather(*[clasificar_async(t, semaforo) for t in mensajes.texto])
    mensajes["claude"] = [ficha.categoria for ficha in fichas]
    print(mensajes.claude.value_counts().to_string())
    print("Aciertos:", (mensajes.claude == mensajes.categoria).sum(), "de", len(mensajes))


if __name__ == "__main__":
    asyncio.run(main())
