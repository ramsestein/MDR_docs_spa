---
id: PR-13
titulo: Requisitos específicos para productos con inteligencia artificial
capa: institucional
prioridad: 2
se_presenta_aemps: false
requisitos: [SGC-g, SGC-e, AIA-4, AIA-5, AIA-6.1, AIA-50, ISO13485-7.3.9]
campos:
  - id: PR13.gobierno_datos
    pregunta: "¿Qué reglas de gobierno de datos se aplican al entrenamiento y la validación (origen, calidad, representatividad, separación de conjuntos, anonimización o seudonimización)?"
    obligatorio: true
    evidencias: [política de datos, procedimientos del data lab]
  - id: PR13.sesgo
    pregunta: "¿Cómo se evalúan el sesgo y el rendimiento por subgrupos (sexo, edad, otros relevantes)? ¿Qué diferencia se considera aceptable?"
    obligatorio: true
    evidencias: []
  - id: PR13.reentrenamiento
    cubre: [ISO13485-7.3.9]
    pregunta: "¿Se permiten modelos que aprenden en uso? ¿Cómo se gestiona el reentrenamiento (siempre como cambio controlado, con modelo bloqueado por versión)?"
    obligatorio: true
    evidencias: []
  - id: PR13.ai_act
    pregunta: "¿Cómo se documenta el encaje en el AI Act (no alto riesgo por el art. 6.1 según MDCG 2025-6, prácticas prohibidas, transparencia, alfabetización)?"
    obligatorio: true
    evidencias: []
  - id: PR13.iso42001
    pregunta: "¿El hospital tiene o prepara un sistema de gestión de IA (ISO/IEC 42001)? ¿Cómo se relaciona con este SGC?"
    obligatorio: false
    evidencias: [certificado, manual del SGIA]
---

# PR-13 · Requisitos específicos para productos con inteligencia artificial

Aplica a todo producto que incorpore modelos de aprendizaje automático. Los entregables por producto son COM-30 (datos), COM-31 (modelo) y COM-71 (AI Act).

## 1. Gobierno de datos

[[PENDIENTE PR13.gobierno_datos]]

## 2. Sesgo y rendimiento por subgrupos

[[PENDIENTE PR13.sesgo]]

## 3. Modelos bloqueados y reentrenamiento

[[PENDIENTE PR13.reentrenamiento]]

Regla por defecto: el modelo en producción está **bloqueado** e identificado por versión (pesos, código, preprocesado, umbral). Todo reentrenamiento es un cambio significativo (PR-02).

## 4. Encaje en el AI Act

[[PENDIENTE PR13.ai_act]]

Punto de partida, según MDCG 2025-6: un producto in-house del art. 5.5 no pasa por organismo notificado, y por tanto no es sistema de IA de alto riesgo por el art. 6.1 del AI Act. Se mantienen la prohibición de las prácticas del art. 5, la alfabetización del art. 4 y la transparencia del art. 50 cuando aplique. Debe comprobarse también que el uso no encaja en ningún supuesto del anexo III.

## 5. Relación con un sistema de gestión de IA

[[PENDIENTE PR13.iso42001]]

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
