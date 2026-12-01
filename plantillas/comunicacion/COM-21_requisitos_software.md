---
id: COM-21
titulo: Especificación de requisitos del software
capa: comunicacion
prioridad: 2
se_presenta_aemps: false
requisitos: [SGC-g, MDR-ANEXO-I, IEC62304-5.2, IEC82304-1-4, ISO13485-7.2]
campos:
  - id: COM21.requisitos_uso
    pregunta: "Requisitos de uso del producto (IEC 82304-1 §4): ¿qué necesitan los usuarios para usarlo de forma segura y eficaz en su entorno (tareas, contexto, integración, disponibilidad)? Son la base de la validación."
    obligatorio: true
    evidencias: [especificación de usuario, entrevistas con clínicos]
  - id: COM21.funcionales
    pregunta: "¿Qué requisitos funcionales tiene (entradas, cálculo, salidas, presentación, alertas)?"
    obligatorio: true
    evidencias: [especificación, historias de usuario]
  - id: COM21.rendimiento
    pregunta: "¿Qué requisitos de rendimiento clínico y técnico debe cumplir (p. ej. AUROC mínima, calibración, latencia, disponibilidad)?"
    obligatorio: true
    evidencias: []
  - id: COM21.seguridad_datos
    pregunta: "¿Qué requisitos de seguridad, protección de datos y control de acceso tiene?"
    obligatorio: true
    evidencias: [COM-51]
  - id: COM21.riesgos
    pregunta: "¿Qué requisitos salen de las medidas de control de riesgos de COM-13?"
    obligatorio: true
    evidencias: [COM-13]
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

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
