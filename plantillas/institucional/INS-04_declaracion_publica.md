---
id: INS-04
titulo: Declaración pública respecto a la fabricación y uso de productos in house (anexo I AEMPS)
capa: institucional
prioridad: 1
se_presenta_aemps: true
requisitos: [MDR-5.5-e, AEMPS-ANEXO-I, AEMPS-12-A]
campos:
  - id: INS04.forma_lugar
    pregunta: "¿De qué forma y en qué lugar se hará pública la declaración? (Recomendado: página web oficial del hospital, en una sección visible.)"
    obligatorio: true
    evidencias: [URL]
  - id: INS04.rgsf_no_cumplidos
    pregunta: "¿Algún producto no cumple plenamente algún RGSF aplicable? Si es así, numeración del RGSF y justificación motivada (sale de COM-11 de cada producto)."
    obligatorio: true
    evidencias: [COM-11 de cada comunicación]
---

# Declaración pública respecto a la fabricación y uso de productos *in house*

**Nombre del hospital:** {{hospital.nombre}}

**Dirección:** {{hospital.direccion}}

**Forma y lugar en que se hace pública esta declaración:** [[PENDIENTE INS04.forma_lugar]]

{{hospital.nombre}} declara que los productos sanitarios que figuran en la tabla siguiente se fabrican y utilizan exclusivamente en el propio hospital y que cumplen los requisitos generales de seguridad y funcionamiento (RGSF) establecidos en el anexo I del Reglamento (UE) 2017/745. Cuando algún RGSF aplicable no se cumple plenamente, se indica junto con una justificación motivada.

## Productos sanitarios *in house*

{{tabla_productos}}

¹ Clasificación conforme al anexo VIII del Reglamento (UE) 2017/745 (véase MDCG 2021-24).
² Numeración de los RGSF tal como figura en el anexo I del Reglamento (UE) 2017/745.

## RGSF no cumplidos plenamente

[[PENDIENTE INS04.rgsf_no_cumplidos]]

## Firma

Fecha y lugar: ______________________

Nombre, función y firma de la persona responsable de la actividad de fabricación *in house*: {{responsable.nombre}}, {{responsable.cargo}}

______________________

> Nota para el agente: `{{tabla_productos}}` la construye `mdr.py generar institucional` a partir de las fichas de todas las comunicaciones. Hay una sola declaración por hospital y debe actualizarse en la aplicación de la AEMPS cada vez que se añade, modifica o cesa un producto.

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
