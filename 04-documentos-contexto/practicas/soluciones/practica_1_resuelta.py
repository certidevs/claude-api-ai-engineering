"""Solución de la práctica 1 del módulo 4."""


def citas_falsas(documentos, citas):
    """Las citas que no coinciden con su documento."""
    falsas = []
    for cita in citas:
        texto = documentos.get(cita["document_title"])
        if texto is None:
            falsas.append(cita)
            continue
        original = texto[cita["start_char_index"]:cita["end_char_index"]]
        if original != cita["cited_text"]:
            falsas.append(cita)
    return falsas


def fuentes(citas):
    """Textos citados por documento, sin repetir y en orden."""
    agrupadas = {}
    for cita in citas:
        textos = agrupadas.setdefault(cita["document_title"], [])
        if cita["cited_text"] not in textos:
            textos.append(cita["cited_text"])
    return agrupadas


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
