"""Arma el paquete para subir a mano a YouTube Studio los vídeos aprobados que vidIQ no pudo publicar.

Uso: python3 tools/paquete_manual.py
Toma de publicaciones.json las entradas con estado «subir a mano» y sin url, ordenadas por «publicar», y escribe en
subir-a-mano/ un .txt por vídeo (hora, título, descripción, etiquetas y archivos) y un LEEME.md con el calendario.
Si la entrada tiene «nota_subida», se añade al .txt. La descripción sale del borrador aprobado en vidIQ
(subir-a-mano/textos/<postId corto>.txt) si existe; si no, de salida/<id>/descripcion*.txt.
"""
import json
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DEST = RAIZ / "subir-a-mano"

ESTADO = "subir a mano"


def partes(archivo):
    """Devuelve (cuerpo sin la línea de título ni la de «Etiquetas:», etiquetas)."""
    lineas = archivo.read_text(encoding="utf-8").split("\n")
    etiquetas = next((l.split(":", 1)[1].strip() for l in lineas if l.startswith("Etiquetas:")), "")
    cuerpo = "\n".join(l for l in lineas[1:] if not l.startswith("Etiquetas:")).strip()
    return cuerpo, etiquetas


def main():
    pubs = json.loads((RAIZ / "publicaciones.json").read_text(encoding="utf-8"))["publicaciones"]
    plan = sorted((e for e in pubs if e.get("estado") == ESTADO and not e.get("url")), key=lambda e: e["publicar"])
    if not plan:
        print(f"No hay nada con estado «{ESTADO}» pendiente.")
        return
    DEST.mkdir(exist_ok=True)
    for viejo in DEST.glob("[0-9][0-9]-*.txt"):
        viejo.unlink()
    filas = []
    for n, e in enumerate(plan, 1):
        id_, formato, post = e["id"], e["formato"], e.get("vidiq_post", "")[:8]
        hora = datetime.fromisoformat(e["publicar"]).strftime("%d/%m %H:%M")
        nota = e.get("nota_subida", "")
        sal = RAIZ / "salida" / id_
        desc_local = sal / ("descripcion.txt" if formato == "video" else "descripcion-short.txt")
        cuerpo, etiquetas = partes(desc_local)
        aprobado = DEST / "textos" / f"{post}.txt"
        if aprobado.exists():
            cuerpo = aprobado.read_text(encoding="utf-8").strip()
        video = sal / ("video.mp4" if formato == "video" else "short.mp4")
        extras = []
        if formato == "video":
            extras.append(f"Miniatura: salida/{id_}/miniatura.jpg")
            if (sal / "comentario-fijado.txt").exists():
                extras.append(f"Comentario fijado (pégalo y fíjalo): salida/{id_}/comentario-fijado.txt")
        nombre = f"{n:02d}-{'video' if formato == 'video' else 'short'}-{id_}.txt"
        bloque = [
            f"HORA (Argentina): {hora}  ·  Programar como Público",
            f"ARCHIVO: salida/{id_}/{video.name}",
            *extras,
            "",
            "TÍTULO:",
            e["titulo"],
            "",
            "DESCRIPCIÓN:",
            cuerpo,
            "",
            "ETIQUETAS:",
            etiquetas or "(ninguna: déjalo vacío)",
        ]
        if nota:
            bloque += ["", "NOTA: " + nota]
        (DEST / nombre).write_text("\n".join(bloque) + "\n", encoding="utf-8")
        mb = video.stat().st_size / 1e6 if video.exists() else 0
        filas.append(f"| {n} | {hora} | {'Vídeo' if formato == 'video' else 'Short'} | {e['titulo']} | `{nombre}` ({mb:.0f} MB) |")

    leeme = [
        "# Subir a mano a YouTube Studio",
        "",
        "vidIQ no puede publicar mientras YouTube pida verificar la cuenta, así que estos vídeos aprobados se suben a mano.",
        "En YouTube Studio: **Crear → Subir vídeos**, pega título, descripción y etiquetas del .txt, elige",
        "**Visibilidad → Programar** con la hora de la tabla (hora de Argentina) y, en los vídeos largos, sube la miniatura.",
        "",
        "| # | Cuándo | Tipo | Título | Archivo de texto |",
        "|---|---|---|---|---|",
        *filas,
        "",
        "Después de subir cada uno:",
        "- **Shorts:** en «Vídeo relacionado» elige su vídeo largo (cuando ya exista).",
        "- **Vídeos largos:** pega el comentario fijado y fíjalo; añade los Shorts a la pantalla final si quieres.",
        "- Pásame los enlaces y los apunto en `publicaciones.json`. **No hay que publicar los borradores de vidIQ**: saldrían duplicados.",
    ]
    (DEST / "LEEME.md").write_text("\n".join(leeme) + "\n", encoding="utf-8")
    print("\n".join(filas))


if __name__ == "__main__":
    main()
