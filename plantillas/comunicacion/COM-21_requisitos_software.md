---
id: COM-21
titulo: Especificación de requisitos del software
capa: comunicacion
prioridad: 2
se_presenta_aemps: false
requisitos: [SGC-g, MDR-ANEXO-I, IEC82304-1-4, ISO13485-7.2.1, ISO13485-7.2.2, ISO13485-7.3.3, IEC62304-5.2, IEC62304-7.2-7.3]
campos:
  - id: COM21.requisitos_uso
    cubre: [ISO13485-7.2.1]
    pregunta: "Requisitos de uso del producto (IEC 82304-1 §4): ¿qué necesitan los usuarios para usarlo de forma segura y eficaz en su entorno (tareas, contexto, interacción con otros sistemas), incluida la formación necesaria para un uso seguro (ISO 13485 §7.2.1)?"
    obligatorio: true
    evidencias: [especificación de usuario, entrevistas con clínicos]
  - id: COM21.funcionales
    cubre: [ISO13485-7.3.3, IEC62304-5.2]
    pregunta: "¿Qué requisitos funcionales tiene (entradas, cálculo, salidas, presentación, alertas)?"
    obligatorio: true
    evidencias: [especificación, historias de usuario]
  - id: COM21.rendimiento
    cubre: [ISO13485-7.3.3, IEC62304-5.2]
    pregunta: "¿Qué requisitos de rendimiento clínico y técnico debe cumplir (p. ej. AUROC mínima, calibración, latencia, disponibilidad)?"
    obligatorio: true
    evidencias: []
  - id: COM21.seguridad_datos
    cubre: [IEC62304-5.2]
    pregunta: "¿Qué requisitos de seguridad, protección de datos y control de acceso tiene?"
    obligatorio: true
    evidencias: [COM-51]
  - id: COM21.riesgos
    cubre: [ISO13485-7.3.3, IEC62304-5.2, IEC62304-7.2-7.3]
    pregunta: "¿Qué requisitos salen de las medidas de control de riesgos de COM-13?"
    obligatorio: true
    evidencias: [COM-13]
  - id: COM21.revision
    cubre: [ISO13485-7.2.2, ISO13485-7.3.3, IEC62304-5.2]
    pregunta: "¿Quién revisó y aprobó estos requisitos con el servicio clínico antes de empezar a desarrollar (p. ej. un documento funcional acordado y firmado)? ¿Se resolvieron las diferencias? ¿Incluyen criterios de aceptación fijados de antemano (ISO 13485 §7.2.2 y §7.3.3)?"
    obligatorio: true
    evidencias: [documento funcional, acta de aprobación]
---

# Especificación de requisitos del software

**Producto:** {{producto.nombre}} v{{producto.version}}

Cada requisito lleva un identificador (REQ-xxx) que se traza a las pruebas (COM-23) y, si procede, a un riesgo (COM-13).

## 0. Requisitos de uso del producto (validación)

[[PENDIENTE COM21.requisitos_uso]]

## 1. Requisitos funcionales

[[PENDIENTE COM21.funcionales]]

## 2. Requisitos de rendimiento

[[PENDIENTE COM21.rendimiento]]

## 3. Seguridad, protección de datos y acceso

[[PENDIENTE COM21.seguridad_datos]]

## 4. Requisitos derivados del control de riesgos

[[PENDIENTE COM21.riesgos]]

## 5. Revisión y aprobación de los requisitos (ISO 13485 §7.2.2)

[[PENDIENTE COM21.revision]]

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
