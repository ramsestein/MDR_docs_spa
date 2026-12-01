---
id: PR-07
titulo: Ciclo de vida del software sanitario
capa: institucional
prioridad: 2
se_presenta_aemps: false
requisitos: [SGC-b, SGC-g, MDR-5.5-g, AEMPS-5.2]
campos:
  - id: PR07.modelo_desarrollo
    pregunta: "¿Qué metodología de desarrollo se usa (ágil, iterativa)? ¿Cómo se integran en ella los entregables de IEC 62304?"
    obligatorio: true
    evidencias: [guías de desarrollo, estándar interno]
  - id: PR07.herramientas
    pregunta: "¿Qué herramientas se usan (control de versiones, revisión de código, CI/CD, gestión de incidencias, registro de experimentos de ML)?"
    obligatorio: true
    evidencias: []
  - id: PR07.verificacion
    pregunta: "¿Qué tipos de verificación se exigen (pruebas unitarias, integración, sistema, regresión) y con qué cobertura mínima según la clase de seguridad?"
    obligatorio: true
    evidencias: []
  - id: PR07.liberacion
    pregunta: "¿Cómo se libera una versión a producción (criterios, firma, registro, posibilidad de volver atrás)?"
    obligatorio: true
    evidencias: []
  - id: PR07.mantenimiento
    pregunta: "¿Cómo se gestionan los defectos y parches en producción, incluidos los de seguridad?"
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
| Datos y modelo (si es IA) | COM-30, COM-31 |
| Usabilidad | COM-50 |
| Ciberseguridad | COM-51 |

## 2. Herramientas

[[PENDIENTE PR07.herramientas]]

## 3. Verificación

[[PENDIENTE PR07.verificacion]]

## 4. Liberación

[[PENDIENTE PR07.liberacion]]

## 5. Mantenimiento y resolución de problemas

[[PENDIENTE PR07.mantenimiento]]

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
