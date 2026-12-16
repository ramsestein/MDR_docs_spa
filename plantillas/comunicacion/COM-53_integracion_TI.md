---
id: COM-53
titulo: Gestión de riesgos de la integración en la infraestructura TI del hospital
capa: comunicacion
prioridad: 2
se_presenta_aemps: false
requisitos: [IEC80001-1-PROD, ENS-SIS, AEMPS-5.1, MDR-ANEXO-I, ISO13485-4.1.4]
campos:
  - id: COM53.conexiones
    pregunta: "¿Con qué sistemas y redes se conecta el producto (HCE, monitores, LIS, PACS, bus de integración, nube) y por qué interfaces o estándares (HL7 v2, FHIR, DICOM, API propia)?"
    obligatorio: true
    evidencias: [diagrama de integración, COM-22]
  - id: COM53.partes
    pregunta: "¿Quién participa en la evaluación de la conexión (sistemas de información, seguridad TIC, electromedicina, clínico, desarrollo) y quién la aprueba?"
    obligatorio: true
    evidencias: []
  - id: COM53.riesgos
    pregunta: "¿Qué riesgos introduce la conexión para la seguridad, la eficacia y la protección (pérdida o retraso de datos, cambios en sistemas de origen, carga de red, caída de interfaces) y cómo se controlan?"
    obligatorio: true
    evidencias: [análisis de riesgos de integración]
  - id: COM53.cambios_entorno
    cubre: [ISO13485-4.1.4]
    pregunta: "¿Cómo se entera el equipo del producto de los cambios en los sistemas de origen (actualización de la HCE, nuevos códigos de laboratorio) que puedan afectar a sus entradas?"
    obligatorio: true
    evidencias: [procedimiento de gestión de cambios TI]
---

# Gestión de riesgos de la integración en la infraestructura TI

**Producto:** {{producto.nombre}} v{{producto.version}} · Referencias: UNE-EN IEC 80001-1:2021; PR-14.

En la fabricación in-house, el hospital es a la vez fabricante del producto y responsable de la infraestructura donde se conecta. IEC 80001-1 pide gestionar los riesgos antes, durante y después de conectarlo.

## 1. Conexiones e interfaces

Integración institucional: {{infraestructura.integracion_his}}

[[PENDIENTE COM53.conexiones]]

## 2. Partes implicadas y aprobación

[[PENDIENTE COM53.partes]]

## 3. Riesgos de la conexión y controles

[[PENDIENTE COM53.riesgos]]

## 4. Cambios en el entorno

[[PENDIENTE COM53.cambios_entorno]]

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
