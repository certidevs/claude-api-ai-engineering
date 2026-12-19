"""Un evaluador de respuestas con casos, repeticiones y un informe en Markdown.

Cópialo a tu proyecto. Tú decides cómo se responde (responder) y cómo se juzga cada
respuesta (juzgar, que devuelve una lista de sí o no, uno por criterio). El
evaluador repite cada caso y resume el resultado.

    resultados = evaluar(casos, responder, juzgar, repeticiones=3)
    print(informe_markdown(resultados))
"""


def evaluar(casos, responder, juzgar, repeticiones=3):
    """Una fila por caso y repetición, con los criterios cumplidos y el texto."""
    resultados = []
    for repeticion in range(1, repeticiones + 1):
        for caso in casos:
            texto = responder(caso["mensaje"])
            cumplidos = juzgar(caso, texto)
            resultados.append({
                "caso": caso["caso"],
                "repeticion": repeticion,
                "cumplidos": sum(cumplidos),
                "criterios": len(cumplidos),
                "texto": texto,
            })
    return resultados


def resumen(resultados):
    """Totales y porcentaje de criterios cumplidos."""
    cumplidos = sum(r["cumplidos"] for r in resultados)
    criterios = sum(r["criterios"] for r in resultados)
    porcentaje = round(100 * cumplidos / criterios, 1) if criterios else 0.0
    return {"respuestas": len(resultados), "cumplidos": cumplidos,
            "criterios": criterios, "porcentaje": porcentaje}


def informe_markdown(resultados):
    """Una tabla con cada respuesta y su resumen al final."""
    lineas = ["| Caso | Repetición | Criterios cumplidos |", "|---|---|---|"]
    for r in resultados:
        lineas.append(f"| {r['caso']} | {r['repeticion']} | {r['cumplidos']} de {r['criterios']} |")
    total = resumen(resultados)
    lineas += ["", f"Total: {total['cumplidos']} de {total['criterios']} criterios "
               f"({total['porcentaje']} %)."]
    return "\n".join(lineas)
