---
id: COM-24
titulo: Liberación de la versión
capa: comunicacion
prioridad: 2
se_presenta_aemps: false
requisitos: [SGC-g, MDR-5.5-g, AEMPS-5.2, IEC62304-5.8, ISO13485-7.5]
campos:
  - id: COM24.identificacion
    pregunta: "¿Qué identifica de forma única la versión liberada (etiqueta, hash del código, versión del modelo y sus pesos, umbral)?"
    obligatorio: true
    evidencias: [etiqueta de release]
  - id: COM24.criterios
    pregunta: "¿Se cumplen los criterios de liberación de PR-07 (pruebas superadas, validación clínica aceptada, riesgos aceptados, IFU disponibles)?"
    obligatorio: true
    evidencias: []
  - id: COM24.notas
    pregunta: "Notas de la versión: novedades, anomalías conocidas y limitaciones."
    obligatorio: true
    evidencias: [changelog]
---

# Liberación de la versión

**Producto:** {{producto.nombre}} · **Versión:** {{producto.version}}

## 1. Identificación de la versión

[[PENDIENTE COM24.identificacion]]

## 2. Criterios de liberación

[[PENDIENTE COM24.criterios]]

## 3. Notas de la versión

[[PENDIENTE COM24.notas]]

## 4. Aprobación

Responsable técnico: {{equipo.responsable_tecnico}} · Responsable clínico: {{equipo.responsable_clinico}} · Persona responsable in-house: {{responsable.nombre}}

Fecha de puesta en servicio: {{comunicacion.fecha_prevista_puesta_servicio}}

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
