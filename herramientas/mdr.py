#!/usr/bin/env python3
"""Herramienta de apoyo para expedientes in-house de software sanitario
(art. 5.5 Reglamento (UE) 2017/745 y art. 9 RD 192/2023).

Uso:
  python3 herramientas/mdr.py nuevo-institucional
  python3 herramientas/mdr.py nueva-comunicacion <slug>
  python3 herramientas/mdr.py estado [institucional|<slug>]
  python3 herramientas/mdr.py generar [institucional|<slug>]
  python3 herramientas/mdr.py trazabilidad
  python3 herramientas/mdr.py autoauditoria [institucional|<slug>]   (ISO 13485, ISO 14971, IEC 62304)
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("Falta PyYAML: pip install pyyaml")

RAIZ = Path(__file__).resolve().parent.parent
PLANTILLAS = RAIZ / "plantillas"
EXPEDIENTES = RAIZ / "expedientes"
DIR_INST = EXPEDIENTES / "institucional"
DIR_COMS = EXPEDIENTES / "comunicaciones"
REQUISITOS = RAIZ / "normativa" / "requisitos.yaml"

RE_PEND = re.compile(r"\[\[PENDIENTE\s+([\w.\-]+)\s*\]\]")
RE_REV = re.compile(r"\[\[REVISAR\s+([\w.\-]+)\s*\]\]")
RE_NA = re.compile(r"\[\[NO APLICA\s+([\w.\-]+)\s*(?::\s*([^\]]*))?\]\]")
RE_VAR = re.compile(r"\{\{\s*([\w.]+)\s*\}\}")
RE_CUBRE = re.compile(r"<!--\s*cubre:\s*([^>]*?)\s*-->")
VARS_ESPECIALES = {"tabla_productos", "tabla_aplicabilidad_iso13485", "tabla_actividades_iec62304"}
NORMAS_CAMPO = {"ISO13485": "ISO 13485", "ISO14971": "ISO 14971", "IEC62304": "IEC 62304"}


# ---------------------------------------------------------------- utilidades
def leer_md(ruta: Path) -> tuple[dict, str]:
    texto = ruta.read_text(encoding="utf-8")
    if texto.startswith("---"):
        partes = texto.split("---", 2)
        if len(partes) == 3:
            return (yaml.safe_load(partes[1]) or {}), partes[2]
    return {}, texto


def cargar_yaml(ruta: Path) -> dict:
    if not ruta.exists():
        return {}
    return yaml.safe_load(ruta.read_text(encoding="utf-8")) or {}


def cargar_requisitos() -> list[dict]:
    return yaml.safe_load(REQUISITOS.read_text(encoding="utf-8")) or []


def cobertura_doc(fm: dict, cuerpo: str) -> dict[str, list[str]]:
    """Requisitos cubiertos a nivel de campo (`cubre` en la cabecera) o de texto fijo (ancla en el cuerpo).

    Devuelve {requisito: [lugares]}: el id del campo, o 'texto' si es un ancla en el cuerpo.
    """
    out: dict[str, list[str]] = {}
    for c in fm.get("campos", []) or []:
        for r in c.get("cubre", []) or []:
            out.setdefault(r, []).append(c["id"])
    for m in RE_CUBRE.findall(cuerpo):
        for r in (x.strip() for x in m.split(",")):
            if r:
                out.setdefault(r, []).append("texto")
    return out


def aplanar(d: dict, pref: str = "") -> dict:
    out = {}
    for k, v in (d or {}).items():
        clave = f"{pref}{k}"
        if isinstance(v, dict):
            out.update(aplanar(v, clave + "."))
        else:
            out[clave] = v
    return out


def es_pendiente(valor) -> bool:
    return valor is None or (isinstance(valor, str) and not valor.strip())


def fmt_valor(valor) -> str:
    if isinstance(valor, bool):
        return "Sí" if valor else "No"
    if isinstance(valor, list):
        return "; ".join(str(x) for x in valor)
    return str(valor)


def resolver_destino(nombre: str | None) -> list[Path]:
    if nombre in (None, "todo"):
        dirs = [DIR_INST] if DIR_INST.exists() else []
        if DIR_COMS.exists():
            dirs += sorted(p for p in DIR_COMS.iterdir() if p.is_dir())
        return dirs
    if nombre == "institucional":
        return [DIR_INST]
    return [DIR_COMS / nombre]


# ---------------------------------------------------------------- creación
def copiar_plantillas(origenes: list[Path], destino: Path) -> None:
    if destino.exists():
        sys.exit(f"Ya existe {destino.relative_to(RAIZ)}; no se sobrescribe.")
    destino.mkdir(parents=True)
    for origen in origenes:
        for f in sorted(origen.iterdir()):
            if f.is_file():
                shutil.copy2(f, destino / f.name)
    print(f"Creado {destino.relative_to(RAIZ)} ({len(list(destino.iterdir()))} ficheros).")


def cmd_nuevo_institucional(_args) -> None:
    copiar_plantillas([PLANTILLAS / "institucional", PLANTILLAS / "registros"], DIR_INST)
    print("Siguiente paso: rellenar INS-00_ficha.yaml y ejecutar `mdr.py estado institucional`.")


def cmd_nueva_comunicacion(args) -> None:
    slug = args.slug
    if not re.fullmatch(r"[a-z0-9][a-z0-9_\-]*", slug):
        sys.exit("El slug debe ir en minúsculas, sin espacios (letras, números, - o _).")
    if not DIR_INST.exists():
        print("Aviso: aún no existe el expediente institucional (mdr.py nuevo-institucional).")
    copiar_plantillas([PLANTILLAS / "comunicacion"], DIR_COMS / slug)
    print("Siguiente paso: rellenar COM-00_ficha.yaml y ejecutar `mdr.py estado " + slug + "`.")


# ---------------------------------------------------------------- estado
@dataclass
class EstadoDoc:
    id: str
    titulo: str
    prioridad: int
    se_presenta: bool
    pendientes: list = field(default_factory=list)   # (id, pregunta, obligatorio)
    revisar: list = field(default_factory=list)
    no_aplica: list = field(default_factory=list)
    completos: list = field(default_factory=list)
    errores: list = field(default_factory=list)

    @property
    def total(self) -> int:
        return len(self.pendientes) + len(self.revisar) + len(self.no_aplica) + len(self.completos)


def analizar_doc(ruta: Path, vars_disp: set) -> EstadoDoc | None:
    fm, cuerpo = leer_md(ruta)
    if not fm or fm.get("tipo") == "formulario":
        return None
    est = EstadoDoc(fm.get("id", ruta.stem), fm.get("titulo", ""), int(fm.get("prioridad", 3)),
                    bool(fm.get("se_presenta_aemps", False)))
    pend = set(RE_PEND.findall(cuerpo))
    rev = set(RE_REV.findall(cuerpo))
    na = {m[0]: m[1] for m in RE_NA.findall(cuerpo)}
    for c in fm.get("campos", []) or []:
        cid = c["id"]
        oblig = bool(c.get("obligatorio", True))
        if cid in pend:
            est.pendientes.append((cid, c.get("pregunta", ""), oblig))
        elif cid in rev:
            est.revisar.append((cid, c.get("pregunta", ""), oblig))
        elif cid in na:
            if not (na[cid] or "").strip():
                est.errores.append(f"{cid}: NO APLICA sin motivo")
            est.no_aplica.append((cid, na[cid], oblig))
        else:
            est.completos.append(cid)
    ids_fm = {c["id"] for c in fm.get("campos", []) or []}
    for cid in (pend | rev | set(na)) - ids_fm:
        est.errores.append(f"{cid}: marcador sin campo declarado en la cabecera")
    for v in set(RE_VAR.findall(cuerpo)) - vars_disp - VARS_ESPECIALES:
        est.errores.append(f"variable desconocida {{{{{v}}}}}")
    return est


def comprobar_alcance(ficha: dict) -> list[str]:
    avisos = []
    clase = ficha.get("producto.clase")
    if clase is not None and str(clase).strip() not in ("I", "IIa"):
        avisos.append(f"FUERA DE ALCANCE: clase '{clase}'. En España solo I o IIa (RD 192/2023 art. 9.3).")
    if ficha.get("producto.implantable") is True:
        avisos.append("FUERA DE ALCANCE: producto implantable (RD 192/2023 art. 9.3).")
    if ficha.get("comunicacion.subcontratacion") is True:
        avisos.append("FUERA DE ALCANCE: subcontratación de la fabricación (RD 192/2023 art. 9.4).")
    if ficha.get("comunicacion.uso_exclusivo_entidad") is False:
        avisos.append("FUERA DE ALCANCE: uso fuera de la entidad jurídica (MDR 5.5.a).")
    if ficha.get("hospital.es_hospital_rd1277") is False:
        avisos.append("FUERA DE ALCANCE: el centro no es hospital (RD 192/2023 art. 9.1).")
    if ficha.get("unidad_desarrollo.misma_entidad_juridica") is False:
        avisos.append("FUERA DE ALCANCE: la unidad de desarrollo no pertenece a la entidad jurídica (RD 9.4).")
    return avisos


def ficha_de(directorio: Path) -> tuple[dict, dict]:
    """Devuelve (ficha propia aplanada, ficha combinada con la institucional)."""
    inst = aplanar(cargar_yaml(DIR_INST / "INS-00_ficha.yaml")) if DIR_INST.exists() else {}
    if directorio == DIR_INST:
        return inst, inst
    propia = aplanar(cargar_yaml(directorio / "COM-00_ficha.yaml"))
    if not inst:  # sin expediente institucional: usar claves de la plantilla
        plantilla = aplanar(cargar_yaml(PLANTILLAS / "institucional" / "INS-00_ficha.yaml"))
        inst = {k: None for k in plantilla}
    return propia, {**inst, **propia}


def estado_expediente(directorio: Path) -> str:
    if not directorio.exists():
        return f"No existe {directorio.relative_to(RAIZ)}.\n"
    propia, combinada = ficha_de(directorio)
    usa_ia = combinada.get("producto.usa_ia")
    docs = [d for d in (analizar_doc(p, set(combinada)) for p in sorted(directorio.glob("*.md"))) if d]
    nombre = "institucional" if directorio == DIR_INST else directorio.name
    L = [f"# Estado del expediente: {nombre}", ""]

    avisos = comprobar_alcance(combinada)
    if avisos:
        L += ["## ⛔ Guardas de alcance", ""] + [f"- {a}" for a in avisos] + [""]

    ficha_pend = [k for k, v in propia.items() if es_pendiente(v)]
    total = sum(d.total for d in docs) + len(propia)
    hechos = sum(len(d.completos) + len(d.no_aplica) for d in docs) + (len(propia) - len(ficha_pend))
    pct = 100 * hechos / total if total else 0
    L += [f"**Completado:** {hechos}/{total} ({pct:.0f} %). `REVISAR` cuenta como no completado.", ""]

    L += ["## Resumen por documento", "",
          "| Doc | Prio | AEMPS | Completos | NA | Revisar | Pendientes | Título |",
          "|---|---|---|---|---|---|---|---|"]
    for d in docs:
        L.append(f"| {d.id} | {d.prioridad} | {'sí' if d.se_presenta else ''} | {len(d.completos)} | "
                 f"{len(d.no_aplica)} | {len(d.revisar)} | {len(d.pendientes)} | {d.titulo} |")
    L.append("")

    if ficha_pend:
        L += ["## Ficha: datos pendientes", ""] + [f"- `{k}`" for k in ficha_pend] + [""]

    # campos que solo cubren actividades de IEC 62304 no exigidas para la clase del producto
    clase = combinada.get("producto.clase_seguridad_software")
    clase = None if es_pendiente(clase) else str(clase).strip().upper()
    no_exigidos: set[str] = set()
    if clase:
        reqs = {r["id"]: r for r in cargar_requisitos()}
        for p in directorio.glob("*.md"):
            fm, _ = leer_md(p)
            for c in fm.get("campos", []) or []:
                cub = c.get("cubre") or []
                if cub and all(x.startswith("IEC62304-") and clase not in (reqs.get(x, {}).get("clases_62304") or [clase])
                               for x in cub):
                    no_exigidos.add(c["id"])

    for prio in (1, 2, 3):
        items = [(d, c) for d in docs if d.prioridad == prio for c in d.pendientes]
        if not items:
            continue
        L += [f"## Pendientes · prioridad {prio}", ""]
        for d, (cid, preg, oblig) in items:
            nota = "" if oblig else " _(opcional)_"
            if usa_ia is False and d.id in ("COM-30", "COM-31", "COM-32"):
                nota += " _(el producto no usa IA: marcar NO APLICA)_"
            if cid in no_exigidos:
                nota += f" _(IEC 62304 no lo exige en clase {clase}: puede marcarse NO APLICA)_"
            L.append(f"- **{cid}** ({d.id}){nota}: {preg}")
        L.append("")

    rev = [(d, c) for d in docs for c in d.revisar]
    if rev:
        L += ["## Esperando confirmación humana (REVISAR)", ""]
        L += [f"- **{cid}** ({d.id})" for d, (cid, _, _) in rev] + [""]

    errores = [(d, e) for d in docs for e in d.errores]
    if errores:
        L += ["## Errores de formato", ""] + [f"- {d.id}: {e}" for d, e in errores] + [""]
    return "\n".join(L)


def cmd_estado(args) -> None:
    dirs = resolver_destino(args.destino)
    if not dirs:
        print("No hay expedientes. Empieza con `mdr.py nuevo-institucional`.")
        return
    for d in dirs:
        informe = estado_expediente(d)
        if d.exists():
            (d / "ESTADO.md").write_text(informe + "\n", encoding="utf-8")
        print(informe)
        print()


# ---------------------------------------------------------------- generación
def tabla_productos() -> str:
    filas = ["| Servicio del hospital | Identificación del producto | Tipo de producto (PS) | Clase¹ | "
             "Finalidad, usuarios y grupo de pacientes previstos | ¿Se cumplen plenamente los RGSF aplicables? | "
             "RGSF aplicables que no se cumplen plenamente y justificación² |",
             "|---|---|---|---|---|---|---|"]
    if DIR_COMS.exists():
        for d in sorted(p for p in DIR_COMS.iterdir() if p.is_dir()):
            f = aplanar(cargar_yaml(d / "COM-00_ficha.yaml"))
            if f.get("comunicacion.estado") == "cesada":
                continue
            g = lambda k: "[[PENDIENTE ficha:" + k + "]]" if es_pendiente(f.get(k)) else fmt_valor(f.get(k))
            finalidad = (f"{g('producto.finalidad_prevista')} Usuarios: {g('producto.usuarios_previstos')}. "
                         f"Pacientes: {g('producto.grupo_pacientes')}.")
            filas.append(f"| {g('comunicacion.servicio')} | {g('producto.nombre')} v{g('producto.version')} | "
                         f"{g('producto.tipo')} | {g('producto.clase')} | {finalidad} | "
                         f"{g('producto.rgsf_cumplidos_plenamente')} | {g('producto.rgsf_no_cumplidos')} |")
    if len(filas) == 2:
        filas.append("| [[PENDIENTE ficha:sin_comunicaciones]] | | | | | | |")
    return "\n".join(filas)


ETIQ_APLIC = {"aplica": "Aplica", "adaptada": "Aplica adaptada", "condicional": "Aplica si procede",
              "no_aplica": "No aplica"}


def tabla_aplicabilidad_iso13485() -> str:
    filas = ["| Requisito | Contenido | Aplicabilidad | Justificación |", "|---|---|---|---|"]
    for r in cargar_requisitos():
        if not r["id"].startswith("ISO13485-"):
            continue
        filas.append(f"| {r['fuente'].replace('ISO 13485 ', '')} | {r['resumen']} | "
                     f"{ETIQ_APLIC.get(r.get('aplicabilidad', 'aplica'), r.get('aplicabilidad'))} | "
                     f"{r.get('justificacion') or '—'} |")
    return "\n".join(filas)


def tabla_actividades_iec62304(clase) -> str:
    clase = None if es_pendiente(clase) else str(clase).strip().upper()
    filas = ["| Actividad | Clases que la exigen | ¿Exigida para este producto? |", "|---|---|---|"]
    for r in cargar_requisitos():
        if not r["id"].startswith("IEC62304-"):
            continue
        clases = r.get("clases_62304") or ["A", "B", "C"]
        if clase is None:
            exig = "[[PENDIENTE ficha:producto.clase_seguridad_software]]"
        else:
            exig = "Sí" if clase in clases else "No"
        if r.get("aplicabilidad") == "condicional" and exig == "Sí":
            exig = "Sí, si procede"
        filas.append(f"| {r['fuente'].replace('IEC 62304 ', '')} · {r['resumen']} | {', '.join(clases)} | {exig} |")
    return "\n".join(filas)


def resolver_variables(cuerpo: str, ficha: dict) -> str:
    def sust(m):
        k = m.group(1)
        if k == "tabla_productos":
            return tabla_productos()
        if k == "tabla_aplicabilidad_iso13485":
            return tabla_aplicabilidad_iso13485()
        if k == "tabla_actividades_iec62304":
            return tabla_actividades_iec62304(ficha.get("producto.clase_seguridad_software"))
        v = ficha.get(k)
        return f"[[PENDIENTE ficha:{k}]]" if es_pendiente(v) else fmt_valor(v)
    return RE_VAR.sub(sust, cuerpo)


def cmd_generar(args) -> None:
    pandoc = shutil.which("pandoc")
    for d in resolver_destino(args.destino):
        if not d.exists():
            print(f"No existe {d.relative_to(RAIZ)}")
            continue
        _, ficha = ficha_de(d)
        salida = d / "salida"
        salida.mkdir(exist_ok=True)
        n = 0
        for p in sorted(d.glob("*.md")):
            if p.name in ("ESTADO.md", "AUTOAUDITORIA.md"):
                continue
            fm, cuerpo = leer_md(p)
            texto = resolver_variables(cuerpo, ficha).lstrip()
            texto = re.sub(r"^> Nota para el agente:.*$", "", texto, flags=re.M)
            texto = RE_CUBRE.sub("", texto)
            destino = salida / p.name
            destino.write_text(texto, encoding="utf-8")
            if pandoc:
                subprocess.run([pandoc, str(destino), "-o", str(destino.with_suffix(".docx"))], check=False)
            n += 1
        print(f"{d.relative_to(RAIZ)}/salida: {n} documentos" + (" (md + docx)" if pandoc else " (md)"))


# ---------------------------------------------------------------- trazabilidad
def plantillas_info() -> list[tuple[Path, dict, str]]:
    out = []
    for p in sorted(PLANTILLAS.rglob("*.md")):
        fm, cuerpo = leer_md(p)
        if fm:
            out.append((p, fm, cuerpo))
    return out


def cmd_trazabilidad(_args) -> None:
    reqs = cargar_requisitos()
    ids = {r["id"]: r for r in reqs}
    cobertura: dict[str, list[str]] = {i: [] for i in ids}   # documentos que declaran el requisito
    campos_de: dict[str, list[str]] = {i: [] for i in ids}   # "DOC (campo, texto)" para nivel: campo
    desconocidos, problemas = [], []
    tiene_tabla = False
    for _p, fm, cuerpo in plantillas_info():
        did = fm["id"]
        decl = fm.get("requisitos", []) or []
        for r in decl:
            if r in cobertura:
                cobertura[r].append(did)
            else:
                desconocidos.append(f"{did}: {r}")
        cub = cobertura_doc(fm, cuerpo)
        for r, lugares in cub.items():
            if r not in ids:
                desconocidos.append(f"{did}: cubre {r}")
                continue
            campos_de[r].append(f"{did} ({', '.join(sorted(set(lugares)))})")
            if r not in decl:
                problemas.append(f"{did}: cubre {r} pero no lo declara en `requisitos`")
        for r in decl:
            if r in ids and ids[r].get("nivel") == "campo" and r not in cub:
                problemas.append(f"{did}: declara {r} (nivel campo) pero ningún campo ni texto lo cubre")
        if "tabla_aplicabilidad_iso13485" in cuerpo:
            tiene_tabla = True
        if fm.get("tipo") != "formulario":
            decl_c = {c["id"] for c in fm.get("campos", []) or []}
            marc = set(RE_PEND.findall(cuerpo))
            for c in decl_c - marc:
                problemas.append(f"{did}: campo {c} sin marcador PENDIENTE en el cuerpo")
            for c in marc - decl_c:
                problemas.append(f"{did}: marcador {c} sin campo en la cabecera")
    for i, r in ids.items():
        if r.get("aplicabilidad") in ("adaptada", "no_aplica", "condicional") and not r.get("justificacion"):
            problemas.append(f"requisitos.yaml {i}: aplicabilidad '{r['aplicabilidad']}' sin justificación")
    # catálogo de normas: las plantillas citadas deben existir
    normas_ruta = RAIZ / "normativa" / "normas.yaml"
    ids_plantillas = {fm.get("id") for _p, fm, _c in plantillas_info()}
    if normas_ruta.exists():
        for n in yaml.safe_load(normas_ruta.read_text(encoding="utf-8")) or []:
            for pl in n.get("plantillas", []) or []:
                if pl not in ids_plantillas:
                    problemas.append(f"normas.yaml {n['id']}: plantilla inexistente {pl}")

    def cubierto(i: str) -> bool:
        r = ids[i]
        if r.get("nivel") == "campo":
            if r.get("aplicabilidad") == "no_aplica":
                return tiene_tabla if i.startswith("ISO13485-") else bool(r.get("justificacion"))
            return bool(campos_de[i])
        return bool(cobertura[i])

    titulos = {"legal": "Requisitos legales (vinculantes)", "norma": "Normas técnicas (estado de la técnica)",
               "guia": "Guías regulatorias y de buenas prácticas", "reporting": "Guías de comunicación de resultados"}
    L = ["# Matriz de trazabilidad requisito → documento", "",
         "Generada con `python3 herramientas/mdr.py trazabilidad`. No editar a mano.", "",
         "Los requisitos de ISO 13485, ISO 14971 e IEC 62304 se comprueban a nivel de campo: cada entregable debe "
         "estar cubierto por un campo concreto (`cubre` en la cabecera) o por texto fijo del procedimiento "
         "(ancla `<!-- cubre: … -->`).", ""]
    n_campo = 0
    for pref, nombre in NORMAS_CAMPO.items():
        fam = [(i, r) for i, r in ids.items() if i.startswith(pref + "-") and r.get("nivel") == "campo"]
        if not fam:
            continue
        n_campo += len(fam)
        extra = " | Clases (IEC 62304)" if pref == "IEC62304" else ""
        L += [f"## {nombre} por entregables", "",
              f"| Requisito | Fuente | Resumen | Aplicabilidad in-house{extra} | Cubierto por (documento y campo) |",
              "|---|---|---|---|---|" + ("---|" if extra else "")]
        for i, r in fam:
            ap = ETIQ_APLIC.get(r.get("aplicabilidad", "aplica"), r.get("aplicabilidad"))
            if r.get("aplicabilidad") == "no_aplica":
                docs = "INS-01 §2.1 (justificado)" if tiene_tabla else "**SIN JUSTIFICAR**"
            else:
                docs = "; ".join(campos_de[i]) or "**SIN CUBRIR**"
            cl = f" | {', '.join(r.get('clases_62304') or [])}" if extra else ""
            L.append(f"| {i} | {r['fuente']} | {r['resumen']} | {ap}{cl} | {docs} |")
        L.append("")
    for tipo, titulo in titulos.items():
        filas = [(i, r) for i, r in ids.items() if r.get("tipo", "legal") == tipo and r.get("nivel") != "campo"]
        if not filas:
            continue
        L += [f"## {titulo}", "", "| Requisito | Fuente | Resumen | Capa | Documentos |", "|---|---|---|---|---|"]
        for i, r in filas:
            docs = ", ".join(sorted(set(cobertura[i]))) or "**SIN CUBRIR**"
            L.append(f"| {i} | {r['fuente']} | {r['resumen']} | {r['capa']} | {docs} |")
        L.append("")
    (RAIZ / "normativa" / "MATRIZ_TRAZABILIDAD.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    sin = [i for i in ids if not cubierto(i)]
    print(f"Requisitos: {len(ids)} (a nivel de campo: {n_campo}) · sin cubrir: {len(sin)} · "
          f"ids desconocidos: {len(desconocidos)} · problemas de plantilla: {len(problemas)}")
    for x in sin:
        print("  SIN CUBRIR:", x)
    for x in desconocidos:
        print("  DESCONOCIDO:", x)
    for x in problemas:
        print("  PLANTILLA:", x)
    if sin or desconocidos or problemas:
        sys.exit(1)


# ---------------------------------------------------------------- autoauditoría
CLASE_PROPUESTA = {"SIN EVIDENCIA": "Mayor (propuesta)", "INCOMPLETO": "Menor (propuesta)",
                   "NO APLICA DISCUTIBLE": "Menor (propuesta); revisar §4.2.2"}
ORDEN_ESTADO = ["SIN EVIDENCIA", "INCOMPLETO", "NO APLICA DISCUTIBLE", "POR CONFIRMAR",
                "DOCUMENTADO", "NO APLICA"]


def evidencias_expediente(dirs: list[Path]) -> dict[str, list[tuple[str, str, str]]]:
    """{requisito: [(doc, lugar, estado)]} leyendo los documentos rellenados de los expedientes."""
    out: dict[str, list[tuple[str, str, str]]] = {}
    for d in dirs:
        for p in sorted(d.glob("*.md")):
            if p.name in ("ESTADO.md", "AUTOAUDITORIA.md"):
                continue
            fm, cuerpo = leer_md(p)
            if not fm:
                continue
            pend = set(RE_PEND.findall(cuerpo))
            rev = set(RE_REV.findall(cuerpo))
            na = {m[0]: m[1] for m in RE_NA.findall(cuerpo)}
            formulario = fm.get("tipo") == "formulario"
            for r, lugares in cobertura_doc(fm, cuerpo).items():
                for lugar in lugares:
                    if lugar == "texto":
                        estado = "formulario" if formulario else "texto fijo"
                    elif lugar in pend:
                        estado = "pendiente"
                    elif lugar in rev:
                        estado = "revisar"
                    elif lugar in na:
                        estado = "no aplica: " + (na[lugar] or "sin motivo")
                    else:
                        estado = "completo"
                    out.setdefault(r, []).append((fm.get("id", p.stem), lugar, estado))
    return out


def evaluar_requisito(r: dict, ev: list[tuple[str, str, str]], clase=None) -> str:
    if r.get("aplicabilidad") == "no_aplica":
        return "NO APLICA"
    if clase and r.get("clases_62304") and clase not in r["clases_62304"]:
        return "NO APLICA"
    campos = [e for e in ev if e[2] not in ("texto fijo", "formulario")]
    if not ev:
        return "SIN EVIDENCIA"
    if campos and all(e[2].startswith("no aplica") for e in campos):
        return "NO APLICA" if r.get("aplicabilidad") == "condicional" else "NO APLICA DISCUTIBLE"
    if campos:
        pend = [e for e in campos if e[2] == "pendiente"]
        if len(pend) == len(campos):
            return "SIN EVIDENCIA"
        if pend:
            return "INCOMPLETO"
        if any(e[2] == "revisar" for e in campos):
            return "POR CONFIRMAR"
    return "DOCUMENTADO"


def autoauditoria(slug: str | None) -> tuple[str, dict]:
    dirs = [DIR_INST] + ([DIR_COMS / slug] if slug else [])
    reqs = [r for r in cargar_requisitos() if r.get("nivel") == "campo"]
    if not slug:
        reqs = [r for r in reqs if r.get("capa") in ("institucional", "ambas")]
    ev = evidencias_expediente([d for d in dirs if d.exists()])
    clase = None
    if slug:
        c = aplanar(cargar_yaml(DIR_COMS / slug / "COM-00_ficha.yaml")).get("producto.clase_seguridad_software")
        clase = None if es_pendiente(c) else str(c).strip().upper()
    filas = [(r, evaluar_requisito(r, ev.get(r["id"], []), clase), ev.get(r["id"], [])) for r in reqs]
    nombre = slug or "institucional"
    cuenta = {e: sum(1 for f in filas if f[1] == e) for e in ORDEN_ESTADO}
    L = [f"# Autoauditoría ISO 13485, ISO 14971 e IEC 62304 · {nombre}", "",
         "Simulacro generado con `mdr.py autoauditoria`. Compara cada entregable de ISO 13485, ISO 14971 e "
         "IEC 62304 con los campos "
         "del expediente que la cubren. **No sustituye la auditoría interna (PR-15)**: no la hace una persona "
         "independiente ni comprueba registros sobre el terreno. Las clases propuestas son orientativas; las "
         "decide quien audita.", "",
         "| Estado | Nº | Significado |", "|---|---|---|",
         f"| SIN EVIDENCIA | {cuenta['SIN EVIDENCIA']} | Ningún campo que cubra el requisito está rellenado (o falta el documento) |",
         f"| INCOMPLETO | {cuenta['INCOMPLETO']} | Parte de los campos que lo cubren siguen pendientes |",
         f"| NO APLICA DISCUTIBLE | {cuenta['NO APLICA DISCUTIBLE']} | Se ha marcado NO APLICA un campo de un requisito que aplica |",
         f"| POR CONFIRMAR | {cuenta['POR CONFIRMAR']} | Rellenado por el agente, falta la confirmación humana (REVISAR) |",
         f"| DOCUMENTADO | {cuenta['DOCUMENTADO']} | Documentado; falta comprobar que se aplica (registros) |",
         f"| NO APLICA | {cuenta['NO APLICA']} | Excluido con justificación (INS-01 §2.1), por la clase de seguridad del software o porque no se da la condición |", ""]
    if slug and not clase:
        L += ["La clase de seguridad del software (IEC 62304) está pendiente en la ficha: se evalúan todas las "
              "actividades como si fuera clase C.", ""]
    if not slug:
        L += ["Solo se evalúan los requisitos institucionales. Para un producto: `mdr.py autoauditoria <slug>`.", ""]
    for pref, nombre_norma in NORMAS_CAMPO.items():
        fam = [f for f in filas if f[0]["id"].startswith(pref + "-")]
        if not fam:
            continue
        L += [f"## {nombre_norma}: resultado por entregable", "",
              "| Requisito | Aplicabilidad | Estado | Evidencia en el expediente |", "|---|---|---|---|"]
        for r, est, e in sorted(fam, key=lambda f: ORDEN_ESTADO.index(f[1])):
            evid = "; ".join(f"{d}·{lugar} ({s})" for d, lugar, s in e) or "—"
            L.append(f"| {r['fuente']} | {ETIQ_APLIC.get(r.get('aplicabilidad', 'aplica'))} | {est} | {evid} |")
        L.append("")
    hall = [(r, est, e) for r, est, e in filas if est in CLASE_PROPUESTA]
    L += ["## Registro provisional de no conformidades", ""]
    if not hall:
        L += ["Sin hallazgos documentales. Queda verificar la implantación (sección siguiente).", ""]
    for n, (r, est, e) in enumerate(hall, 1):
        if not e:
            obj = "No hay en el expediente ningún documento que cubra este requisito."
        elif est == "NO APLICA DISCUTIBLE":
            obj = "; ".join(f"{d}, campo {lugar}: {s}" for d, lugar, s in e if s.startswith("no aplica"))
        else:
            obj = "; ".join(f"{d}, campo {lugar}: {s}" for d, lugar, s in e
                            if s == "pendiente" or s.startswith("no aplica"))
        L += [f"### AUTO-{n:02d} · {r['fuente']} · {CLASE_PROPUESTA[est]}", "",
              f"- **Situación:** el expediente no documenta lo que exige {r['fuente']}"
              + (" o declara que no aplica sin que la exclusión esté prevista." if est == "NO APLICA DISCUTIBLE" else "."),
              f"- **Requisito:** {r['resumen']}.",
              f"- **Evidencia objetiva:** {obj}",
              f"- **Pregunta del auditor:** {r.get('pregunta_auditor') or '—'}", ""]
    ver = [(r, est) for r, est, _ in filas if est in ("DOCUMENTADO", "POR CONFIRMAR")]
    if ver:
        L += ["## Verificación de la implantación", "",
              "Lo documentado hay que demostrarlo con registros. Preguntas para la entrevista:", ""]
        L += [f"- **{r['fuente']}** ({est.lower()}): {r.get('pregunta_auditor')}" for r, est in ver
              if r.get("pregunta_auditor")]
        L.append("")
    return "\n".join(L), cuenta


def cmd_autoauditoria(args) -> None:
    if not DIR_INST.exists():
        sys.exit("Falta el expediente institucional (mdr.py nuevo-institucional): el SGC se audita desde ahí.")
    if args.destino in (None, "todo"):
        slugs = sorted(p.name for p in DIR_COMS.iterdir() if p.is_dir()) if DIR_COMS.exists() else []
        destinos = slugs or [None]
    elif args.destino == "institucional":
        destinos = [None]
    else:
        if not (DIR_COMS / args.destino).exists():
            sys.exit(f"No existe la comunicación {args.destino}.")
        destinos = [args.destino]
    for slug in destinos:
        informe, cuenta = autoauditoria(slug)
        destino = (DIR_COMS / slug) if slug else DIR_INST
        (destino / "AUTOAUDITORIA.md").write_text(informe + "\n", encoding="utf-8")
        print(f"{destino.relative_to(RAIZ)}/AUTOAUDITORIA.md: "
              + " · ".join(f"{e.lower()} {n}" for e, n in cuenta.items()))


# ---------------------------------------------------------------- main
def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("nuevo-institucional").set_defaults(f=cmd_nuevo_institucional)
    p = sub.add_parser("nueva-comunicacion")
    p.add_argument("slug")
    p.set_defaults(f=cmd_nueva_comunicacion)
    for nombre, f in (("estado", cmd_estado), ("generar", cmd_generar)):
        p = sub.add_parser(nombre)
        p.add_argument("destino", nargs="?", default=None, help="institucional | <slug> | (vacío = todo)")
        p.set_defaults(f=f)
    sub.add_parser("trazabilidad").set_defaults(f=cmd_trazabilidad)
    p = sub.add_parser("autoauditoria", help="simulacro de auditoría ISO 13485 sobre un expediente")
    p.add_argument("destino", nargs="?", default=None)
    p.set_defaults(f=cmd_autoauditoria)
    args = ap.parse_args()
    args.f(args)


if __name__ == "__main__":
    main()
