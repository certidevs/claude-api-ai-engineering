"""Revisa las propuestas de cambio de talla que ha dejado el asistente."""
import json
from pathlib import Path


def revisar(fichero=Path("propuestas.json")):
    propuestas = json.loads(fichero.read_text())

    for propuesta in propuestas:
        if propuesta["estado"] != "pendiente":
            continue
        print(f"Pedido {propuesta['pedido_id']}: {propuesta['producto']}, talla {propuesta['talla']}")
        print(f"Motivo: {propuesta['motivo']}")
        decision = input("¿Aprobar? (s/n) ")
        propuesta["estado"] = "aprobada" if decision == "s" else "rechazada"
        print("Queda", propuesta["estado"])

    fichero.write_text(json.dumps(propuestas, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    revisar()
