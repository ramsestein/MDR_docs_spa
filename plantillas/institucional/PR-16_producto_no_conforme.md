---
id: PR-16
titulo: Producto no conforme y avisos de seguridad
capa: institucional
prioridad: 2
se_presenta_aemps: false
requisitos: [SGC-k, SGC-l, ISO13485-7.2.3, ISO13485-8.3.1, ISO13485-8.3.2, ISO13485-8.3.3, ISO13485-8.3.4]
campos:
  - id: PR16.deteccion
    cubre: [ISO13485-8.3.1]
    pregunta: "¿Cuándo se considera no conforme una versión (prueba fallida, defecto descubierto, rendimiento en uso por debajo del umbral de COM-60, diferencia entre el artefacto desplegado y el validado)? ¿Quién lo declara y cómo se impide que se libere o se siga usando?"
    obligatorio: true
    evidencias: []
  - id: PR16.concesion
    cubre: [ISO13485-8.3.2]
    pregunta: "¿Quién puede autorizar que una versión se libere con anomalías conocidas (concesión), con qué análisis de riesgo y dónde se registra? (Por producto, en COM-24.)"
    obligatorio: true
    evidencias: []
  - id: PR16.tras_entrega
    cubre: [ISO13485-8.3.3]
    pregunta: "Si la no conformidad se descubre con el producto en uso: ¿qué opciones hay (suspender, volver a la versión anterior, limitar el uso), quién decide y cómo se evalúa el efecto en los pacientes ya atendidos?"
    obligatorio: true
    evidencias: []
  - id: PR16.avisos
    cubre: [ISO13485-8.3.3, ISO13485-7.2.3]
    pregunta: "Procedimiento de avisos de seguridad a los usuarios, aplicable en cualquier momento: ¿quién redacta y aprueba el aviso, por qué canales llega a todos los usuarios del producto, cómo se confirma la recepción y en qué plazo? ¿Cuándo hay que comunicarlo antes a la AEMPS (PR-10)?"
    obligatorio: true
    evidencias: [lista de usuarios por producto, plantilla de aviso]
---

# PR-16 · Producto no conforme y avisos de seguridad

## 1. Detección y control de una versión no conforme (ISO 13485 §8.3.1)

[[PENDIENTE PR16.deteccion]]

Cada no conformidad se documenta (REG-01 si procede de un incidente o reclamación; REG-04 o REG-02 en los demás casos) con su evaluación, su investigación y la persona que decide.

## 2. Antes de la liberación: corregir, no liberar o conceder (ISO 13485 §8.3.2)

Una versión no conforme no se libera salvo que se corrija o que se acepte por concesión. La concesión exige justificación, análisis de riesgo, aprobación por la persona autorizada y registro de su identidad.

[[PENDIENTE PR16.concesion]]

## 3. Después de la puesta en servicio (ISO 13485 §8.3.3)

[[PENDIENTE PR16.tras_entrega]]

## 4. Avisos de seguridad

[[PENDIENTE PR16.avisos]]

## 5. Corrección de una versión

<!-- cubre: ISO13485-8.3.4 -->
Corregir una versión es un cambio controlado (PR-02) y pasa por la misma verificación, validación cuando proceda y aprobación que la versión original (ISO 13485 §8.3.4). Un parche urgente no se salta estos pasos; si hace falta actuar antes, se usa la vuelta a la versión anterior o la suspensión.

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
