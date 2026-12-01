---
id: INS-01
titulo: Manual del sistema de gestión de la calidad para software sanitario in-house
capa: institucional
prioridad: 2
se_presenta_aemps: false
requisitos: [MDR-5.5-b, MDR-5.5-g, SGC-a, SGC-c, RD-9.1, AEMPS-5.2, ISO13485-4.1, ISO13485-4.2, ISO13485-5]
campos:
  - id: INS01.alcance
    pregunta: "¿Qué abarca el SGC in-house: qué servicios o unidades diseñan, desarrollan y usan software sanitario propio?"
    obligatorio: true
    evidencias: [organigrama, memoria de la unidad, resolución de creación]
  - id: INS01.exclusiones
    pregunta: "¿Hay apartados del modelo (art. 10.9 MDR) que no apliquen? (p. ej. UDI). Justifícalo."
    obligatorio: true
    evidencias: []
  - id: INS01.politica
    pregunta: "¿Cuál es la política de calidad para el software sanitario propio (compromisos de la dirección)?"
    obligatorio: true
    evidencias: [política de calidad existente, plan estratégico]
  - id: INS01.organizacion
    pregunta: "¿Quién hace qué? Roles: dirección, persona responsable, responsable del SGC, desarrollo, validación clínica, vigilancia, protección de datos, seguridad TIC."
    obligatorio: true
    evidencias: [organigrama, RACI]
  - id: INS01.integracion
    pregunta: "¿Cómo se integra con otros sistemas de gestión del hospital (ISO 9001, 27001, 42001, ENS, calidad asistencial)?"
    obligatorio: false
    evidencias: [certificados, manuales existentes]
---

# Manual del sistema de gestión de la calidad

**Hospital:** {{hospital.nombre}} · **Entidad jurídica:** {{hospital.entidad_juridica}}
**Versión:** {{calidad.version_manual}} · **Aprobado por:** {{calidad.organo_aprobacion}} · **Fecha:** {{calidad.fecha_aprobacion_manual}}

## 1. Objeto y base normativa

Este manual describe el sistema de gestión de la calidad (SGC) bajo el que {{hospital.nombre}} diseña, desarrolla, pone en servicio, mantiene y retira **software sanitario fabricado y utilizado exclusivamente en el propio hospital**, según el art. 5.5.b del Reglamento (UE) 2017/745 y el art. 9 del RD 192/2023.

El SGC toma como modelo los elementos del art. 10.9 del MDR, como recomienda la guía MDCG 2023-1, y como referencia del estado del arte las normas: {{calidad.normas_referencia}}. No se exige certificación.

## 2. Alcance

[[PENDIENTE INS01.alcance]]

Limitaciones del alcance, derivadas de la normativa:

- Solo productos de **clase I o IIa**, no implantables (RD 192/2023 art. 9.3).
- Uso exclusivo dentro de {{hospital.entidad_juridica}}. Sin transferencia, venta ni cesión (MDR 5.5.a; RD 9.6-9.7).
- Sin subcontratación de ninguna actividad de fabricación (RD 9.4). Los proveedores de componentes y servicios (nube, librerías, modelos de terceros) se gestionan según PR-04.

### 2.1 Exclusiones y adaptaciones

[[PENDIENTE INS01.exclusiones]]

## 3. Política de calidad

[[PENDIENTE INS01.politica]]

## 4. Organización y responsabilidades

[[PENDIENTE INS01.organizacion]]

- Persona responsable de la fabricación in-house (RD 9.5): {{responsable.nombre}}, {{responsable.cargo}}.
- Responsable del SGC: {{calidad.responsable_sgc}} ({{calidad.unidad_responsable_sgc}}).
- Responsable de vigilancia (RD 35.3): {{vigilancia.nombre}}.
- Unidad de desarrollo: {{unidad_desarrollo.nombre}}.

## 5. Mapa de procesos y correspondencia con el art. 10.9 MDR

| Art. 10.9 | Elemento | Procedimiento |
|---|---|---|
| a | Estrategia de cumplimiento y gestión de modificaciones | PR-02 |
| b | Identificación de RGSF aplicables | PR-07 + COM-11 (por producto) |
| c | Responsabilidad de la dirección | PR-03; INS-02 |
| d | Recursos, competencias y proveedores | PR-04 |
| e | Gestión de riesgos | PR-05 |
| f | Evaluación clínica (validación y experiencia clínica) | PR-06 |
| g | Realización del producto (ciclo de vida del software) | PR-07, PR-13 |
| h | UDI | No aplica a productos in-house |
| i | Seguimiento tras la puesta en servicio | PR-08 |
| j | Comunicación con la AEMPS y los usuarios | PR-09 |
| k | Vigilancia | PR-10 |
| l | CAPA | PR-11 |
| m | Seguimiento, medición, análisis y mejora | PR-12 |
| — | Control de documentos y registros, archivo | PR-01 |
| — | Seguridad de la información y red TI (ENS, ISO 27001, IEC 80001-1) | PR-14 |
| — | Normas y guías aplicadas, certificaciones | INS-05 |

## 6. Integración con otros sistemas de gestión

[[PENDIENTE INS01.integracion]]

## 7. Revisión por la dirección

Se describe en PR-03.

## 8. Registros (formularios)

| Formulario | Uso |
|---|---|
| REG-01 | Incidente o reclamación |
| REG-02 | CAPA |
| REG-03 | Revisión anual de beneficio y necesidad del producto |
| REG-04 | Solicitud y aprobación de cambio |
| REG-05 | Formación |
| REG-06 | Evaluación de proveedor |
| REG-07 | Vigilancia de equivalentes en el mercado |

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
