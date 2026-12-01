# MDR_docs_spa

Base para preparar, con ayuda de un modelo de lenguaje, la documentación de **software sanitario y sistemas de IA fabricados in-house** en hospitales españoles: art. 5.5 del Reglamento (UE) 2017/745 (MDR) y art. 9 del Real Decreto 192/2023.

## Alcance

- Solo **software e IA** con calificación de producto sanitario.
- Solo **clase I o IIa**, no implantables (en España no se permite in-house de IIb, III ni implantables).
- La calificación y la clasificación llegan **resueltas**: este repositorio no las decide, solo las documenta.
- Genérico para cualquier hospital español.

## Cómo funciona

La documentación tiene dos capas:

| Capa | Cuándo | Qué incluye |
|---|---|---|
| **Institucional** | Una vez por hospital | Ficha del hospital, manual del SGC, designación de la persona responsable, responsable de vigilancia, declaración pública única (anexo I AEMPS), procedimientos PR-01 a PR-13 y formularios de registro |
| **Comunicación** | Una por producto y servicio | Ficha del producto, los documentos que se presentan a la AEMPS (descripción general, justificación de no alternativa, declaración de disponibilidad del anexo II) y el expediente que debe existir y entregarse en 15 días si se pide (RGSF, riesgos, ciclo de vida del software, datos y modelo, validación clínica, usabilidad, ciberseguridad, instrucciones de uso, seguimiento, protección de datos, AI Act) |

Cada plantilla declara en su cabecera **qué preguntas** hay que responder y **qué requisitos legales** cubre. El modelo (Claude u otro) sigue `AGENTS.md`:

1. Le subes documentación (protocolo, memoria del proyecto, README del repositorio, informes…) y rellena todo lo que pueda, marcando lo inferido para que lo revises.
2. Te pregunta lo que falta, por orden de prioridad.
3. Te dice en cada momento qué está completo, qué espera tu confirmación y qué falta.
4. Genera los documentos finales en Markdown y DOCX.

## Uso rápido

```bash
pip install pyyaml            # pandoc opcional, para DOCX
python3 herramientas/mdr.py nuevo-institucional
python3 herramientas/mdr.py nueva-comunicacion mi-producto
python3 herramientas/mdr.py estado                 # informe de pendientes (también en ESTADO.md)
python3 herramientas/mdr.py generar mi-producto    # documentos finales en expedientes/.../salida/
python3 herramientas/mdr.py trazabilidad           # comprueba que todos los requisitos están cubiertos
```

Después abre una sesión con el modelo en la raíz del repositorio y dile, por ejemplo: *"Vamos a preparar la comunicación de `mi-producto`. Te subo el protocolo."*

## Estructura

```
AGENTS.md                     # instrucciones para el modelo (alcance, convenciones, flujo)
normativa/
  requisitos.yaml             # 107 requisitos: legales (MDR, RD 192/2023, AEMPS, AI Act, RGPD) y cláusulas de
                              # normas y guías (ISO 13485, ISO 14971, ISO/TS 24971-2, IEC 62304, 82304-1,
                              # 62366-1, 81001-5-1, 80001-1, ENS, MDCG 2020-1, GMLP, TRIPOD+AI, DECIDE-AI)
  normas.yaml                 # catálogo de normas: versión, armonización MDR, certificable, plantillas
  certificaciones.md          # qué es obligatorio, qué está armonizado, qué certificar
  MATRIZ_TRAZABILIDAD.md      # generada: requisito → documento
  fuentes.md                  # normativa, guías y normas técnicas (APA)
plantillas/
  institucional/              # INS-00 a INS-05, PR-01 a PR-14
  registros/                  # REG-01 a REG-07 (formularios de funcionamiento)
  comunicacion/               # COM-00 a COM-71 (incluye mantenimiento, GMLP, TRIPOD+AI, integración TI)
expedientes/                  # trabajo real (ignorado por git por defecto)
herramientas/mdr.py
```

## Convenciones de los documentos

- **Fichas YAML** (`INS-00_ficha.yaml`, `COM-00_ficha.yaml`): datos estructurados, la fuente única de verdad. Los documentos los citan como `{{producto.nombre}}`.
- **Marcadores de campo:** `[[PENDIENTE id]]`, `[[REVISAR id]]` (lo ha rellenado el modelo y una persona debe confirmarlo), `[[NO APLICA id: motivo]]`.

## Confidencialidad

`expedientes/` está en `.gitignore`. Los expedientes reales contienen información interna del hospital: trabaja en un fork privado o quita la regla solo si el repositorio es privado.

## Aviso

Este repositorio ayuda a estructurar y completar la documentación; no sustituye el criterio de la persona responsable, de los servicios jurídicos ni de la AEMPS. Comprueba la vigencia de la normativa, las guías y las tasas antes de presentar.
