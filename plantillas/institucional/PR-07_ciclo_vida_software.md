---
id: PR-07
titulo: Ciclo de vida del software sanitario
capa: institucional
prioridad: 2
se_presenta_aemps: false
requisitos: [SGC-b, SGC-g, MDR-5.5-g, AEMPS-5.2, ISO13485-5.5.1, ISO13485-7.1, ISO13485-7.3.2, ISO13485-7.5.1, ISO13485-7.5.3, ISO13485-7.5.4, ISO13485-7.5.9, ISO13485-8.2.6, ISO13485-8.3.4, IEC62304-5.1, IEC62304-5.5, IEC62304-5.6, IEC62304-6.1]
campos:
  - id: PR07.modelo_desarrollo
    cubre: [ISO13485-7.3.2, ISO13485-7.1, IEC62304-5.1]
    pregunta: "¿Qué metodología de desarrollo se usa (ágil, iterativa)? ¿Cómo se integran en ella los entregables de IEC 62304?"
    obligatorio: true
    evidencias: [guías de desarrollo, estándar interno]
  - id: PR07.herramientas
    cubre: [IEC62304-5.1]
    pregunta: "¿Qué herramientas se usan (control de versiones, revisión de código, CI/CD, gestión de incidencias, registro de experimentos de ML)?"
    obligatorio: true
    evidencias: []
  - id: PR07.verificacion
    cubre: [IEC62304-5.5, IEC62304-5.6]
    pregunta: "¿Qué tipos de verificación se exigen (pruebas unitarias, integración, sistema, regresión) y con qué cobertura mínima según la clase de seguridad?"
    obligatorio: true
    evidencias: []
  - id: PR07.liberacion
    cubre: [ISO13485-7.5.1, ISO13485-8.2.6, ISO13485-5.5.1]
    pregunta: "¿Cómo se libera una versión a producción (criterios, firma, registro, posibilidad de volver atrás)?"
    obligatorio: true
    evidencias: []
  - id: PR07.mantenimiento
    cubre: [ISO13485-7.5.4, ISO13485-8.3.4, IEC62304-6.1]
    pregunta: "¿Cómo se gestionan los defectos y parches en producción, incluidos los de seguridad?"
    obligatorio: true
    evidencias: []
  - id: PR07.instalacion
    cubre: [ISO13485-7.5.3]
    pregunta: "¿Qué comprobaciones se hacen al desplegar una versión en producción (prueba de humo, comparación de salidas con el entorno de validación, comprobación del hash) y dónde se registran (ISO 13485 §7.5.3)?"
    obligatorio: true
    evidencias: []
  - id: PR07.trazabilidad
    cubre: [ISO13485-7.5.9]
    pregunta: "¿Cómo se registra qué versión del producto, y con qué datos de entrada, generó cada salida mostrada para cada paciente (registros de ejecución con versión y hash)? ¿Cuánto tiempo se conservan (ISO 13485 §7.5.9)?"
    obligatorio: true
    evidencias: []
---

# PR-07 · Ciclo de vida del software sanitario

Referencias: UNE-EN 62304 (procesos del ciclo de vida), UNE-EN 82304-1 (software de salud) y RGSF 17 del anexo I del MDR.

## 1. Metodología

[[PENDIENTE PR07.modelo_desarrollo]]

Para cada producto se determina la **clase de seguridad del software** (A, B o C según IEC 62304), que modula el rigor de los entregables. Los entregables por producto son:

| Entregable | Documento del expediente |
|---|---|
| Plan de desarrollo | COM-20 |
| Requisitos de software | COM-21 |
| Arquitectura y SOUP | COM-22 |
| Verificación | COM-23 |
| Liberación y versión | COM-24 |
| Mantenimiento y resolución de problemas | COM-25 |
| Datos, modelo y buenas prácticas de ML (si es IA) | COM-30, COM-31, COM-32 |
| Usabilidad | COM-50 |
| Ciberseguridad | COM-51 |
| Integración en la infraestructura TI | COM-53 |

Rigor según la clase de seguridad (IEC 62304):

| Actividad | A | B | C |
|---|---|---|---|
| Plan de desarrollo, requisitos, verificación de sistema, liberación, mantenimiento, configuración, resolución de problemas | Sí | Sí | Sí |
| Arquitectura e identificación de SOUP con sus requisitos | — | Sí | Sí |
| Diseño detallado | — | — | Sí (por unidad) |
| Verificación de unidades e integración | — | Sí | Sí, con criterios adicionales |

Para modelos de aprendizaje automático, los procesos de ingeniería de datos y de construcción del modelo se integran en este ciclo siguiendo ISO/IEC 5338, IEC PAS 63621 (gestión de datos) y PR-13. La segunda edición de IEC 62304 (software de salud, niveles de rigor I y II, ciclo de IA) sigue en borrador: no se aplica hasta que se publique.

## 2. Herramientas

[[PENDIENTE PR07.herramientas]]

## 3. Verificación

[[PENDIENTE PR07.verificacion]]

## 4. Liberación

[[PENDIENTE PR07.liberacion]]

## 5. Mantenimiento, gestión de la configuración y resolución de problemas (IEC 62304 §6, §8, §9)

[[PENDIENTE PR07.mantenimiento]]

Cada producto concreta su plan de mantenimiento en COM-25.

## 6. Despliegue en producción (ISO 13485 §7.5.3)

[[PENDIENTE PR07.instalacion]]

## 7. Trazabilidad de las salidas (ISO 13485 §7.5.9)

[[PENDIENTE PR07.trazabilidad]]

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
