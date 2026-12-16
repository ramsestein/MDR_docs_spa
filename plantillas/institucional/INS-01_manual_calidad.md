---
id: INS-01
titulo: Manual del sistema de gestión de la calidad para software sanitario in-house
capa: institucional
prioridad: 2
se_presenta_aemps: false
requisitos: [MDR-5.5-b, MDR-5.5-g, SGC-a, SGC-c, RD-9.1, AEMPS-5.2, ISO13485-4.1.1, ISO13485-4.1.2, ISO13485-4.1.3, ISO13485-4.2.1, ISO13485-4.2.2, ISO13485-5.1-5.2, ISO13485-5.3, ISO13485-5.5.1, ISO13485-5.5.2]
campos:
  - id: INS01.alcance
    pregunta: "¿Qué abarca el SGC in-house: qué servicios o unidades diseñan, desarrollan y usan software sanitario propio?"
    obligatorio: true
    evidencias: [organigrama, memoria de la unidad, resolución de creación]
  - id: INS01.exclusiones
    cubre: [ISO13485-4.2.2]
    pregunta: "La tabla de aplicabilidad de ISO 13485 se genera desde normativa/requisitos.yaml. ¿Hay alguna adaptación propia del hospital además de esa tabla (p. ej. otro apartado del art. 10.9 MDR que no aplique)? Justifícala, o indica que no hay ninguna."
    obligatorio: true
    evidencias: []
  - id: INS01.politica
    cubre: [ISO13485-5.3, ISO13485-5.1-5.2]
    pregunta: "¿Cuál es la política de calidad para el software sanitario propio? Debe comprometerse a cumplir los requisitos regulatorios y de los usuarios y a mantener la eficacia del SGC (no basta con 'mejorar continuamente'), servir de marco a los objetivos, comunicarse al equipo y revisarse periódicamente."
    obligatorio: true
    evidencias: [política de calidad existente, plan estratégico]
  - id: INS01.organizacion
    cubre: [ISO13485-5.5.1]
    pregunta: "¿Quién hace qué? Roles: dirección, persona responsable, representante de la dirección, responsable del SGC, desarrollo, validación clínica, vigilancia, protección de datos, seguridad TIC. ¿Quién verifica y libera cada versión y con qué independencia respecto a quien la desarrolla?"
    obligatorio: true
    evidencias: [organigrama, RACI]
  - id: INS01.integracion
    pregunta: "¿Cómo se integra con otros sistemas de gestión del hospital (ISO 9001, 27001, 42001, ENS, calidad asistencial)?"
    obligatorio: false
    evidencias: [certificados, manuales existentes]
  - id: INS01.roles
    cubre: [ISO13485-4.1.1]
    pregunta: "¿Qué papel regulatorio asume el hospital para estos productos (fabricante in-house según el art. 5.5 MDR)? ¿Tiene otro papel (p. ej. distribuidor de otros productos) que quede fuera de este SGC? ¿Qué unidades internas intervienen en el ciclo de vida y con qué función?"
    obligatorio: true
    evidencias: [organigrama, resolución de creación de la unidad]
  - id: INS01.representante
    cubre: [ISO13485-5.5.2]
    pregunta: "¿Quién es el representante de la dirección para el SGC (miembro de la dirección con autoridad sobre el sistema; puede coincidir con la persona responsable de INS-02)? Confirma que puede impedir una liberación o suspender un producto y que esa decisión solo puede revocarla la dirección del hospital, por escrito y con motivo."
    obligatorio: true
    evidencias: [nombramiento, organigrama]
  - id: INS01.procesos
    cubre: [ISO13485-4.1.2, ISO13485-4.1.3]
    pregunta: "¿Cómo se gradúa el control de los procesos según el riesgo para el paciente (clase del producto, clase de seguridad del software IEC 62304)? Revisa el mapa de procesos del apartado 5 y ajusta lo que no corresponda."
    obligatorio: true
    evidencias: []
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

### 2.1 Aplicabilidad de ISO 13485: exclusiones y adaptaciones

<!-- cubre: ISO13485-4.2.2 -->
La tabla siguiente recoge, para cada requisito de ISO 13485, si aplica a la fabricación in-house de software y, cuando no aplica o se adapta, por qué. Se genera desde `normativa/requisitos.yaml`.

{{tabla_aplicabilidad_iso13485}}

No se excluye el diseño y desarrollo (§7.3): el hospital diseña los productos. Las cláusulas 4 y 5 aplican siempre.

Adaptaciones propias del hospital:

[[PENDIENTE INS01.exclusiones]]

### 2.2 Papel regulatorio y unidades que intervienen

[[PENDIENTE INS01.roles]]

## 3. Política de calidad

[[PENDIENTE INS01.politica]]

## 4. Organización y responsabilidades

[[PENDIENTE INS01.organizacion]]

- Persona responsable de la fabricación in-house (RD 9.5): {{responsable.nombre}}, {{responsable.cargo}}.
- Responsable del SGC: {{calidad.responsable_sgc}} ({{calidad.unidad_responsable_sgc}}).
- Responsable de vigilancia (RD 35.3): {{vigilancia.nombre}}.
- Unidad de desarrollo: {{unidad_desarrollo.nombre}}.

### Representante de la dirección (ISO 13485 §5.5.2)

[[PENDIENTE INS01.representante]]

## 5. Mapa de procesos y correspondencia con el art. 10.9 MDR

<!-- cubre: ISO13485-4.1.3 -->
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
| — | Auditoría interna (ISO 13485 §8.2.4) | PR-15 |
| — | Producto no conforme y avisos de seguridad (ISO 13485 §8.3) | PR-16 |
| — | Seguridad de la información y red TI (ENS, ISO 27001, IEC 80001-1) | PR-14 |
| — | Normas y guías aplicadas, certificaciones | INS-05 |

Graduación del control según el riesgo:

[[PENDIENTE INS01.procesos]]

## 6. Integración con otros sistemas de gestión

[[PENDIENTE INS01.integracion]]

## 7. Revisión por la dirección

Se describe en PR-03.

## 8. Estructura documental y registros

<!-- cubre: ISO13485-4.2.1 -->
La documentación del SGC tiene cuatro niveles: este manual (INS-01); los procedimientos institucionales (PR-01 a PR-16) y las designaciones (INS-02 a INS-05); la documentación de cada producto (COM-00 a COM-71, con el índice del expediente en COM-05); y los registros (REG-01 a REG-12).

| Formulario | Uso |
|---|---|
| REG-01 | Incidente o reclamación |
| REG-02 | CAPA |
| REG-03 | Revisión anual de beneficio y necesidad del producto |
| REG-04 | Solicitud y aprobación de cambio |
| REG-05 | Formación |
| REG-06 | Evaluación de proveedor |
| REG-07 | Vigilancia de equivalentes en el mercado |
| REG-08 | Acta de revisión por la dirección |
| REG-09 | Programa y plan de auditoría interna |
| REG-10 | Informe de auditoría y registro de no conformidades |
| REG-11 | Registro de dependencias de datos y sistemas |
| REG-12 | Inventario y validación de herramientas de software |

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
