---
id: COM-24
titulo: Liberación de la versión
capa: comunicacion
prioridad: 2
se_presenta_aemps: false
requisitos: [SGC-g, MDR-5.5-g, AEMPS-5.2, ISO13485-5.5.1, ISO13485-7.3.4, ISO13485-7.5.1, ISO13485-7.5.8, ISO13485-7.5.11, ISO13485-8.2.6, ISO13485-8.3.2, IEC62304-5.8, IEC62304-8.1]
campos:
  - id: COM24.identificacion
    cubre: [ISO13485-7.5.8, ISO13485-7.3.4, IEC62304-5.8, IEC62304-8.1]
    pregunta: "¿Qué identifica de forma única la versión liberada (etiqueta, hash del código, versión del modelo y sus pesos, umbral)?"
    obligatorio: true
    evidencias: [etiqueta de release]
  - id: COM24.criterios
    cubre: [ISO13485-8.2.6, ISO13485-7.5.1, IEC62304-5.8]
    pregunta: "¿Se cumplen los criterios de liberación de PR-07 (pruebas superadas, validación clínica aceptada, riesgos aceptados, IFU disponibles)?"
    obligatorio: true
    evidencias: []
  - id: COM24.notas
    cubre: [IEC62304-5.8]
    pregunta: "Notas de la versión: novedades, anomalías conocidas y limitaciones."
    obligatorio: true
    evidencias: [changelog]
  - id: COM24.concesion
    cubre: [ISO13485-8.3.2, IEC62304-5.8]
    pregunta: "Si la versión se libera con anomalías conocidas: para cada una, ¿qué riesgo supone (COM-13), por qué es aceptable y quién autoriza la concesión (ISO 13485 §8.3.2)? Si no hay ninguna, márcalo NO APLICA con 'sin anomalías conocidas'."
    obligatorio: true
    evidencias: []
  - id: COM24.autorizacion
    cubre: [ISO13485-8.2.6, ISO13485-5.5.1]
    pregunta: "¿Quién autoriza la liberación (nombre y cargo) y en qué fecha? ¿Es independiente de quien desarrolló la versión? ¿El hash liberado coincide con el verificado (COM-23) y el validado (COM-41) (ISO 13485 §8.2.6)?"
    obligatorio: true
    evidencias: []
  - id: COM24.construccion
    cubre: [IEC62304-5.8, ISO13485-7.5.11]
    pregunta: "¿Cómo se construyó la versión liberada (procedimiento y entorno reproducibles, dependencias fijadas), dónde se archivan el código, el modelo y la documentación de esa versión, y cómo se asegura que llega a producción sin alterarse (IEC 62304 §5.8.5, §5.8.7 y §5.8.8)?"
    obligatorio: true
    evidencias: []
---

# Liberación de la versión

**Producto:** {{producto.nombre}} · **Versión:** {{producto.version}}

## 1. Identificación de la versión

[[PENDIENTE COM24.identificacion]]

## 2. Criterios de liberación

[[PENDIENTE COM24.criterios]]

## 2.1 Construcción, archivo y entrega (IEC 62304 §5.8)

[[PENDIENTE COM24.construccion]]

## 3. Notas de la versión

[[PENDIENTE COM24.notas]]

## 4. Aprobación

### 4.1 Concesión de anomalías conocidas (ISO 13485 §8.3.2)

[[PENDIENTE COM24.concesion]]

### 4.2 Autorización de la liberación (ISO 13485 §8.2.6)

[[PENDIENTE COM24.autorizacion]]

Responsable técnico: {{equipo.responsable_tecnico}} · Responsable clínico: {{equipo.responsable_clinico}} · Persona responsable in-house: {{responsable.nombre}}

Fecha de puesta en servicio: {{comunicacion.fecha_prevista_puesta_servicio}}

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
