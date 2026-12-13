"""Cifras de la sección 2 del README ("Lo que muestran los datos"), calculadas con la tabla que usa
la app: data/publicaciones/publicaciones.json (530 medidas revisadas).

Calcula:
  1. los totales: medidas, resoluciones y medidas de municipalidades de Lima Metropolitana;
  2. las medidas por municipalidad de Lima Metropolitana (las 10 primeras);
  3. las medidas por tipo de exigencia, con una clasificación por palabras clave del texto de
     cada medida (ver TIPOS, más abajo);
  4. las medidas por año de publicación en el Diario Oficial El Peruano.

No usa IA ni internet. Los distritos se comparan sin tildes ni mayúsculas, como en
ai/semaforo.py ("Rimac" y "Rímac" son el mismo distrito).

Uso (desde la raíz del repo):
    python -m scripts.hallazgos              # imprime las tablas
    python -m scripts.hallazgos --csv        # además escribe scripts/tipo_exigencia.csv,
                                             # con el tipo asignado a cada medida, para revisarlo
"""

from __future__ import annotations

import csv
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TABLA = RAIZ / "data" / "publicaciones" / "publicaciones.json"
SALIDA_CSV = Path(__file__).resolve().parent / "tipo_exigencia.csv"
TOP_DISTRITOS = 10

# --- Tipo de exigencia ---------------------------------------------------------------------
# Los datos no traen un campo con el tipo de exigencia. La columna "materia" viene solo del
# listado de INDECOPI (falta en las medidas que trajo solo el scraper) y mezcla materias y
# procedimientos ("Barreras diversas", "Telecomunicaciones", "Requisitos y restricciones del
# Gobierno Local"...). Por eso el tipo se asigna con el texto de la medida: se prueban las reglas
# en orden y gana la primera que coincide (texto sin tildes y en minúsculas).
TIPOS = [
    ("Horarios de atención o de venta", r"horari"),
    ("Cobros (derechos de trámite, arbitrios y aportes)",
     r"\bcobro|derecho de tramit|\bpag(o|ar)\b|arbitrio|s/ ?\d|\bsoles\b|\buit\b|aportes? reglamentario"),
    ("Plazos, vigencias, suspensiones y silencio administrativo",
     r"silencio administrativo|plazo|vigencia|^(la |el )?(calificacion|suspension)"),
    ("Prohibiciones y restricciones de ubicación o de actividad",
     r"^(la |el |los |las )?(siguientes )?(prohibicion|impedimento|restriccion|limitacion)|^de instalar|distancia minima"),
    ("Documentos y requisitos para tramitar",
     r"\bpresenta(r|cion)|\bcopia|adjunt|certificad|constancia|declaracion jurada|\bplanos?\b|croquis|fotomontaje"
     r"|carta (de|fianza)|estudios?\b|memoria descriptiva|\binforme|indicar el numero|requisito|contar con"),
    ("Condiciones técnicas u operativas", r"^(la |las |los )?(siguientes )?(exigencias?|obligacion|imposicion)"),
]
OTRO_TIPO = "Otras (filas que no describen una exigencia)"


def sin_tildes(texto: str | None) -> str:
    texto = unicodedata.normalize("NFKD", texto or "")
    return " ".join("".join(c for c in texto if not unicodedata.combining(c)).lower().split())


def tipo_de_exigencia(medida: str) -> str:
    texto = re.sub(r"^se declaro que constituye barrera burocratica ilegal ", "", sin_tildes(medida))
    # Solo la descripción de la exigencia: se corta donde empieza la norma que la contiene
    # ("..., materializada en el artículo 4 de la Ordenanza ..."), que nombra otros trámites
    texto = re.split(r",? (?:materializad|consignad|contenid|dispuest)[oa]s? (?:en|por)\b", texto)[0]
    for tipo, patron in TIPOS:
        if re.search(patron, texto):
            return tipo
    return OTRO_TIPO


def nombre_municipalidad(distrito: str) -> str:
    """'Lima (Metropolitana)' es la Municipalidad Metropolitana de Lima (en la app, el Cercado)."""
    return "Municipalidad Metropolitana de Lima" if distrito == "Lima (Metropolitana)" else distrito


def tabla(titulo: str, conteo: list[tuple[str, int]], total: int) -> str:
    filas = [f"\n### {titulo}\n", "| | Medidas | % |", "|---|---:|---:|"]
    filas += [f"| {k} | {v} | {100 * v / total:.0f} % |" for k, v in conteo]
    return "\n".join(filas)


def main(exportar_csv: bool = False) -> None:
    medidas = json.loads(TABLA.read_text(encoding="utf-8"))
    lima = [m for m in medidas if not m["referencia_fuera_de_lima"]]

    # Un nombre por distrito, aunque venga con o sin tildes: el más frecuente
    nombres: dict[str, Counter] = {}
    for m in lima:
        nombres.setdefault(sin_tildes(m["distrito"]), Counter())[m["distrito"]] += 1
    canonico = {clave: c.most_common(1)[0][0] for clave, c in nombres.items()}
    por_distrito = Counter(nombre_municipalidad(canonico[sin_tildes(m["distrito"])]) for m in lima)

    print("## Totales\n")
    print(f"- Medidas: {len(medidas)}, en {len({m['numero_resolucion'] for m in medidas})} resoluciones")
    print(f"- Con efectos generales según la revisión: {sum(m['efectos_generales'] for m in medidas)}")
    print(f"- De municipalidades de Lima Metropolitana: {len(lima)}, en "
          f"{len({m['numero_resolucion'] for m in lima})} resoluciones y {len(por_distrito)} municipalidades "
          f"(la Metropolitana de Lima y {len(por_distrito) - 1} distritales)")
    print(f"- Fuera de Lima Metropolitana (solo precedente): {len(medidas) - len(lima)}")
    fechas = sorted(m["fecha_publicacion"] for m in lima)
    print(f"- Publicaciones de Lima Metropolitana: del {fechas[0]} al {fechas[-1]}")

    orden = sorted(por_distrito.items(), key=lambda kv: (-kv[1], sin_tildes(kv[0])))
    print(tabla(f"Lima Metropolitana: las {TOP_DISTRITOS} municipalidades con más medidas",
                orden[:TOP_DISTRITOS], len(lima)))

    tipos = {m["id_medida"]: tipo_de_exigencia(m["medida"]) for m in medidas}
    print(tabla("Lima Metropolitana: medidas por tipo de exigencia",
                Counter(tipos[m["id_medida"]] for m in lima).most_common(), len(lima)))

    for nombre, grupo in [("Lima Metropolitana", lima), ("todas las medidas (530)", medidas)]:
        print(tabla(f"{nombre}: medidas por año de publicación en el Diario Oficial El Peruano",
                    sorted(Counter(m["fecha_publicacion"][:4] for m in grupo).items()), len(grupo)))
    print("\nOjo: el listado de INDECOPI cubre 2017–06/11/2026 y el scraper del Diario Oficial El Peruano, "
          "01/01/2025–10/11/2026 (incluye comisiones regionales), así que 2025 y 2026 tienen dos "
          "fuentes. 2026 llega solo hasta el 10/11/2026.")

    if exportar_csv:
        with SALIDA_CSV.open("w", encoding="utf-8-sig", newline="") as f:  # utf-8-sig: tildes en Excel
            w = csv.writer(f)
            w.writerow(["id_medida", "lima_metropolitana", "distrito", "numero_resolucion",
                        "fecha_publicacion", "tipo_de_exigencia", "medida"])
            for m in medidas:
                w.writerow([m["id_medida"], "no" if m["referencia_fuera_de_lima"] else "sí", m["distrito"],
                            m["numero_resolucion"], m["fecha_publicacion"], tipos[m["id_medida"]], m["medida"]])
        print(f"\nClasificación de cada medida: {SALIDA_CSV.relative_to(RAIZ)}")


if __name__ == "__main__":
    main(exportar_csv="--csv" in sys.argv[1:])
