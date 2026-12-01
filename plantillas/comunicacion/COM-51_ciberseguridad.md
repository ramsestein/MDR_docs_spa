---
id: COM-51
titulo: Ciberseguridad y protección de la información
capa: comunicacion
prioridad: 2
se_presenta_aemps: false
requisitos: [MDR-ANEXO-I, AEMPS-5.3, RGPD-25-32, AEMPS-5.1, IEC81001-5-1-REQ, IEC81001-5-1-IMP, IEC81001-5-1-REL, MDCG2019-16-OPER, ENS-SIS]
campos:
  - id: COM51.requisitos
    pregunta: "¿Qué requisitos de seguridad tiene el producto (autenticación con el sistema del hospital, autorización por roles, cifrado en tránsito y reposo, registros de auditoría, integridad de entradas y del modelo)?"
    obligatorio: true
    evidencias: [COM-21, documentación de seguridad]
  - id: COM51.amenazas
    pregunta: "Modelo de amenazas: activos, superficies de ataque, amenazas (acceso no autorizado, manipulación de entradas o del modelo, envenenamiento de datos, fuga de datos, indisponibilidad) y su evaluación de riesgo."
    obligatorio: true
    evidencias: [análisis de amenazas (STRIDE u otro)]
  - id: COM51.diseno
    pregunta: "¿Cómo se aplican el diseño seguro y la defensa en profundidad (segmentación de red, mínimo privilegio, secretos fuera del código, contenedores)?"
    obligatorio: true
    evidencias: [COM-22]
  - id: COM51.implementacion
    pregunta: "¿Qué prácticas de codificación segura y revisión se aplican (revisión de código, análisis estático, análisis de dependencias)?"
    obligatorio: true
    evidencias: [configuración de CI]
  - id: COM51.pruebas
    pregunta: "¿Qué pruebas de seguridad se han hecho (pruebas de las mitigaciones, escaneo de vulnerabilidades, prueba de penetración) y con qué resultado?"
    obligatorio: true
    evidencias: [informes de pruebas de seguridad]
  - id: COM51.vulnerabilidades
    pregunta: "¿Cómo se vigilan y gestionan las vulnerabilidades de los componentes (SBOM, avisos, plazos de parcheo según gravedad)?"
    obligatorio: true
    evidencias: [COM-22, COM-25]
  - id: COM51.info_operadores
    pregunta: "¿Qué información de seguridad se da a los usuarios y a sistemas del hospital (requisitos mínimos del entorno, configuración segura, responsabilidades, contacto para incidentes)? (MDCG 2019-16)"
    obligatorio: true
    evidencias: [COM-52, COM-53]
  - id: COM51.ens
    pregunta: "Si el hospital es del sector público (o presta servicio a él): ¿en qué sistema y categoría del ENS se encuadra el producto y qué medidas aplican?"
    obligatorio: true
    evidencias: [análisis de categorización ENS, declaración de aplicabilidad]
  - id: COM51.aprobacion_tic
    pregunta: "¿Ha revisado el producto el servicio de seguridad de la información del hospital? ¿Con qué resultado?"
    obligatorio: true
    evidencias: [informe de seguridad TIC]
---

# Ciberseguridad y protección de la información

**Producto:** {{producto.nombre}} v{{producto.version}} · Referencias: RGSF 17.2, 17.4 y 18.8; UNE-EN IEC 81001-5-1; MDCG 2019-16 rev.1; ENS (RD 311/2022) si aplica.

## 1. Requisitos de seguridad

[[PENDIENTE COM51.requisitos]]

## 2. Modelo de amenazas y riesgos de seguridad

[[PENDIENTE COM51.amenazas]]

Los riesgos de seguridad con posible impacto en la seguridad del paciente se trasladan también a COM-13.

## 3. Diseño seguro

[[PENDIENTE COM51.diseno]]

## 4. Implementación segura

[[PENDIENTE COM51.implementacion]]

## 5. Pruebas de seguridad

[[PENDIENTE COM51.pruebas]]

## 6. Gestión de vulnerabilidades y actualizaciones

[[PENDIENTE COM51.vulnerabilidades]]

## 7. Información de seguridad para usuarios y operadores TI

[[PENDIENTE COM51.info_operadores]]

## 8. Esquema Nacional de Seguridad

[[PENDIENTE COM51.ens]]

## 9. Revisión por seguridad de la información del hospital

[[PENDIENTE COM51.aprobacion_tic]]

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
