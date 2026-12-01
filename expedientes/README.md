# Expedientes

Aquí se crean las copias de trabajo de las plantillas:

- `institucional/`: `python3 herramientas/mdr.py nuevo-institucional`
- `comunicaciones/<slug>/`: `python3 herramientas/mdr.py nueva-comunicacion <slug>`

Cada expediente tiene un `ESTADO.md` (generado por `mdr.py estado`) y una carpeta `salida/` con los documentos finales (generada por `mdr.py generar`).

Por defecto, su contenido no se sube a git (ver `.gitignore`).
