---
id: PR-10
titulo: Vigilancia de incidentes y acciones correctivas de seguridad
capa: institucional
prioridad: 2
se_presenta_aemps: false
requisitos: [SGC-k, RD-35.2, RD-35.3, AEMPS-VIG, MDR-5.5-h, ISO13485-8.2.2, ISO13485-8.2.3, ISO13485-8.3.3, IEC62304-9.1-9.4]
campos:
  - id: PR10.deteccion
    cubre: [ISO13485-8.2.2, IEC62304-9.1-9.4]
    pregunta: "¿Cómo detecta y comunica internamente un usuario un posible incidente con el software (canal, formulario, plazo)?"
    obligatorio: true
    evidencias: [procedimiento de notificación de incidentes del centro]
  - id: PR10.evaluacion
    cubre: [ISO13485-8.2.3]
    pregunta: "¿Quién evalúa si el incidente es grave y en qué plazo?"
    obligatorio: true
    evidencias: []
  - id: PR10.medidas_inmediatas
    cubre: [ISO13485-8.3.3]
    pregunta: "¿Qué medidas inmediatas se pueden tomar (suspender el producto, volver a la versión anterior, aviso a usuarios)? ¿Quién las autoriza?"
    obligatorio: true
    evidencias: []
  - id: PR10.reclamaciones
    cubre: [ISO13485-8.2.2]
    pregunta: "¿Cómo se decide si una comunicación es una reclamación? ISO 13485 la define en sentido amplio: cualquier comunicación escrita, electrónica u oral que alegue deficiencias de identidad, calidad, durabilidad, fiabilidad, usabilidad, seguridad o rendimiento de un producto en uso. ¿Quién lo decide, cuándo se investiga, cómo se justifica no investigar y cómo se intercambia información con terceros (proveedores, otras unidades) que hayan contribuido?"
    obligatorio: true
    evidencias: []
  - id: PR10.criterios_notificacion
    cubre: [ISO13485-8.2.3]
    pregunta: "¿Qué criterio y qué plazo se aplican para decidir si se notifica a la AEMPS, incluidos los casos que podrían haber causado daño? ¿Se registra también la decisión de no notificar y su motivo (ISO 13485 §8.2.3)?"
    obligatorio: true
    evidencias: []
---

# PR-10 · Vigilancia de incidentes y acciones correctivas de seguridad

Responsable de vigilancia del centro: {{vigilancia.nombre}} (INS-03).

## 1. Detección y comunicación interna

[[PENDIENTE PR10.deteccion]]

## 2. Evaluación

### 2.1 ¿Es una reclamación?

[[PENDIENTE PR10.reclamaciones]]

### 2.2 ¿Es un incidente grave?

[[PENDIENTE PR10.evaluacion]]

Un incidente es **grave** si ha provocado, podría haber provocado o podría provocar, directa o indirectamente, la muerte, un deterioro grave del estado de salud o una amenaza grave para la salud pública (MDR art. 2.65).

## 3. Notificación a la AEMPS

[[PENDIENTE PR10.criterios_notificacion]]

- **Incidentes graves:** se notifican de inmediato por **NotificaPS**, indicando que se trata de un producto in-house.
- **Acciones correctivas de seguridad previstas:** se comunican antes de aplicarlas a **psvigilancia@aemps.es**, con la identificación y finalidad del producto, los motivos, los riesgos, las acciones que deben hacer los usuarios y las medidas preventivas del hospital.

## 4. Medidas inmediatas

[[PENDIENTE PR10.medidas_inmediatas]]

## 5. Integración con la seguridad del paciente

Los incidentes con el software se comunican también al sistema de notificación de seguridad del paciente del hospital (p. ej. el que siga la UNE 179003), para que el análisis asistencial y el regulatorio no vayan por separado.

## 6. Registro y seguimiento

Cada incidente se registra en REG-01. Las causas se analizan y, si procede, se abre una CAPA (REG-02). Después se actualizan la gestión de riesgos (COM-13) y la revisión anual (REG-03).

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
