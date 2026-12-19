"""Práctica 1: comprobar las citas antes de enseñarlas.

Cada cita dice el documento, las posiciones de inicio y fin del texto citado y el
texto citado. Tu programa puede comprobar que la cita es fiel al documento, y
agrupar las citas por fuente para mostrarlas. No hace falta la API: los documentos
y las citas son datos escritos a mano.

1. citas_falsas(documentos, citas): devuelve las citas cuyo texto no coincide con
   el trozo del documento entre start_char_index y end_char_index. Si el documento
   de la cita no existe en documentos, también es falsa.
2. fuentes(citas): un diccionario que va de cada título de documento a la lista de
   textos citados de ese documento, sin repetir y en el orden en que aparecen.

Cada cita es un diccionario con las claves document_title, start_char_index,
end_char_index y cited_text.

Ejecuta:

    uv run python 04-documentos-contexto/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""


def citas_falsas(documentos, citas):
    """Las citas que no coinciden con su documento."""
    raise NotImplementedError("Pendiente: escribe citas_falsas() en practica_1.py")


def fuentes(citas):
    """Textos citados por documento, sin repetir y en orden."""
    raise NotImplementedError("Pendiente: escribe fuentes() en practica_1.py")


DOCUMENTOS = {
    "devoluciones": "Devuelve el producto en 30 días. El envío de vuelta corre a cargo del cliente.",
    "garantia": "Garantía de tres años. No cubre el desgaste por uso.",
}


def cita(titulo, inicio, fin):
    return {"document_title": titulo, "start_char_index": inicio, "end_char_index": fin,
            "cited_text": DOCUMENTOS[titulo][inicio:fin]}


def comprobar():
    buena = cita("devoluciones", 0, 31)
    assert buena["cited_text"] == "Devuelve el producto en 30 días"
    mala = {**buena, "cited_text": "Devuelve el producto en 14 días"}
    sin_documento = {**buena, "document_title": "envios"}
    assert citas_falsas(DOCUMENTOS, [buena, mala, sin_documento]) == [mala, sin_documento], (
        "citas_falsas() debe devolver las citas que no coinciden, en orden")
    assert citas_falsas(DOCUMENTOS, [buena]) == []

    otra = cita("garantia", 0, 21)
    desplazada = {**otra, "start_char_index": 1}
    assert citas_falsas(DOCUMENTOS, [desplazada]) == [desplazada], (
        "Una cita con las posiciones desplazadas no coincide con su documento")

    citas = [buena, cita("garantia", 0, 21), cita("devoluciones", 0, 31), mala]
    assert fuentes(citas) == {
        "devoluciones": ["Devuelve el producto en 30 días", "Devuelve el producto en 14 días"],
        "garantia": ["Garantía de tres años"],
    }, "fuentes() debe agrupar por documento, sin repetir textos"
    assert fuentes([]) == {}


if __name__ == "__main__":
    comprobar()
    print("Todas las comprobaciones pasan.")
