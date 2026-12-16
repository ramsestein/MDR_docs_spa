---
id: COM-20
titulo: Plan de desarrollo del software
capa: comunicacion
prioridad: 2
se_presenta_aemps: false
requisitos: [SGC-g, AEMPS-5.2, MDR-ANEXO-I, ISO13485-7.3.2, ISO13485-7.3.5, ISO13485-7.3.10, ISO13485-7.5.11, IEC62304-4.3, IEC62304-4.4, IEC62304-5.1, IEC62304-8.1]
campos:
  - id: COM20.clase_seguridad
    cubre: [IEC62304-4.3]
    pregunta: "¿Qué clase de seguridad de software (IEC 62304: A, B o C) tiene y por qué? (C si un fallo puede contribuir a una lesión grave o la muerte, incluso con medidas externas.)"
    obligatorio: true
    evidencias: [COM-13]
  - id: COM20.ciclo
    cubre: [ISO13485-7.3.2, IEC62304-5.1]
    pregunta: "¿Cómo se ha organizado el desarrollo de este producto (fases, hitos, revisiones de diseño)?"
    obligatorio: true
    evidencias: [plan de proyecto, historial del repositorio]
  - id: COM20.configuracion
    cubre: [ISO13485-7.3.10, ISO13485-7.5.11, IEC62304-5.1, IEC62304-8.1]
    pregunta: "¿Dónde está el código, cómo se versiona y cómo se identifica cada versión liberada (etiquetas, hash)?"
    obligatorio: true
    evidencias: [URL del repositorio interno]
  - id: COM20.normas
    cubre: [IEC62304-5.1]
    pregunta: "¿Qué normas o guías específicas se han seguido para este producto?"
    obligatorio: false
    evidencias: []
  - id: COM20.revisiones
    cubre: [ISO13485-7.3.5]
    pregunta: "¿Qué revisiones del diseño se han hecho (p. ej. tras requisitos, tras verificación, antes de liberar), quién participó (al menos una persona que no haya desarrollado esa parte, y un perfil clínico) y dónde están las actas (ISO 13485 §7.3.5)?"
    obligatorio: true
    evidencias: [actas de revisión]
  - id: COM20.legado
    cubre: [IEC62304-4.4]
    pregunta: "¿El producto reutiliza software no desarrollado con este proceso (código de un proyecto de investigación, scripts previos, otra aplicación)? Si es así: qué parte, qué riesgos y anomalías conocidas tiene, y qué documentación falta y cómo se compensa (IEC 62304 §4.4). Si todo se ha desarrollado con este proceso, márcalo NO APLICA."
    obligatorio: true
    evidencias: []
---

# Plan de desarrollo del software

**Producto:** {{producto.nombre}} v{{producto.version}} · Procedimiento: PR-07.

## 1. Clase de seguridad del software

Clase: {{producto.clase_seguridad_software}}

[[PENDIENTE COM20.clase_seguridad]]

<!-- cubre: IEC62304-4.3 -->
Actividades de IEC 62304 que se exigen según la clase de seguridad de este producto ({{producto.clase_seguridad_software}}):

{{tabla_actividades_iec62304}}

## 2. Organización del desarrollo

[[PENDIENTE COM20.ciclo]]

Equipo: responsable técnico {{equipo.responsable_tecnico}}; responsable clínico {{equipo.responsable_clinico}}.

## 3. Gestión de la configuración

[[PENDIENTE COM20.configuracion]]

## 4. Normas y guías aplicadas

[[PENDIENTE COM20.normas]]

## 5. Revisiones del diseño (ISO 13485 §7.3.5)

[[PENDIENTE COM20.revisiones]]

## 6. Software heredado (IEC 62304 §4.4)

[[PENDIENTE COM20.legado]]

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
