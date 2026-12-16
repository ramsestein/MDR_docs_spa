---
id: COM-23
titulo: Plan e informe de verificación del software
capa: comunicacion
prioridad: 2
se_presenta_aemps: false
requisitos: [SGC-g, MDR-ANEXO-I, AEMPS-5.2, MDCG2020-1-TEC, ISO13485-7.3.4, ISO13485-7.3.6, ISO13485-7.3.8, ISO13485-7.5.6, IEC62304-5.5, IEC62304-5.6, IEC62304-5.7, IEC62304-7.2-7.3, IEC62304-9.5-9.8]
campos:
  - id: COM23.estrategia
    cubre: [ISO13485-7.3.6, IEC62304-5.5, IEC62304-5.6, IEC62304-5.7]
    pregunta: "¿Qué pruebas se han hecho (unitarias, integración, sistema, regresión, pruebas con datos reales en entorno de validación)?"
    obligatorio: true
    evidencias: [informes de CI, plan de pruebas]
  - id: COM23.trazabilidad
    cubre: [ISO13485-7.3.4, ISO13485-7.3.6, IEC62304-5.7, IEC62304-7.2-7.3]
    pregunta: "¿Cada requisito de COM-21 tiene al menos una prueba con resultado? ¿Hay una matriz o puede generarse desde el repositorio?"
    obligatorio: true
    evidencias: [matriz de trazabilidad]
  - id: COM23.resultados
    cubre: [ISO13485-7.3.6, IEC62304-5.7, IEC62304-9.5-9.8]
    pregunta: "¿Qué resultados se obtuvieron? ¿Quedan anomalías abiertas y por qué son aceptables?"
    obligatorio: true
    evidencias: [informe de pruebas]
  - id: COM23.equivalencia
    cubre: [ISO13485-7.3.8, ISO13485-7.5.6]
    pregunta: "Transferencia a producción (ISO 13485 §7.3.8): ¿cómo se ha demostrado que el artefacto desplegado (contenedor, consulta SQL, modelo convertido o exportado) produce los mismos resultados que el validado? Indica la prueba, la muestra, la tolerancia aceptada y el resultado."
    obligatorio: true
    evidencias: [informe de prueba de equivalencia]
---

# Verificación del software

**Producto:** {{producto.nombre}} v{{producto.version}}

## 1. Estrategia de verificación

[[PENDIENTE COM23.estrategia]]

## 2. Trazabilidad requisito → prueba

[[PENDIENTE COM23.trazabilidad]]

| Requisito (COM-21) | Prueba | Resultado | Fecha |
|---|---|---|---|
| | | | |

## 3. Resultados y anomalías conocidas

[[PENDIENTE COM23.resultados]]

## 4. Transferencia a producción: equivalencia del artefacto desplegado (ISO 13485 §7.3.8)

[[PENDIENTE COM23.equivalencia]]

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
