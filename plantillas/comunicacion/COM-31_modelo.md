---
id: COM-31
titulo: Descripción y rendimiento técnico del modelo (model card)
capa: comunicacion
prioridad: 2
se_presenta_aemps: false
solo_ia: true
requisitos: [SGC-g, AEMPS-5.3, AIA-6.1, GMLP-6, MDCG2020-1-TEC]
campos:
  - id: COM31.arquitectura
    pregunta: "¿Qué tipo de modelo es, qué variables de entrada usa y cómo se preprocesan?"
    obligatorio: true
    evidencias: [código, artículo]
  - id: COM31.entrenamiento
    pregunta: "¿Cómo se entrenó (algoritmo, hiperparámetros, selección de modelo, manejo de desbalance y ausentes)?"
    obligatorio: true
    evidencias: [registro de experimentos]
  - id: COM31.rendimiento
    pregunta: "¿Qué rendimiento tiene en el conjunto de prueba (discriminación con IC 95 %, calibración, sensibilidad y especificidad en el umbral elegido, valores predictivos con la prevalencia esperada)?"
    obligatorio: true
    evidencias: [informe de resultados]
  - id: COM31.subgrupos
    pregunta: "¿Cuál es el rendimiento por subgrupos (sexo, edad, otros relevantes)? ¿Hay diferencias relevantes?"
    obligatorio: true
    evidencias: []
  - id: COM31.umbral
    pregunta: "¿Cómo se eligió el umbral de decisión o la presentación de la salida (probabilidad, categoría)?"
    obligatorio: true
    evidencias: []
  - id: COM31.explicabilidad
    pregunta: "¿Qué información se muestra al usuario para interpretar la salida (variables principales, incertidumbre)?"
    obligatorio: false
    evidencias: []
  - id: COM31.limitaciones
    pregunta: "¿Qué limitaciones conocidas tiene (poblaciones no representadas, datos que no puede manejar, condiciones de fallo)?"
    obligatorio: true
    evidencias: []
---

# Descripción y rendimiento técnico del modelo

**Producto:** {{producto.nombre}} v{{producto.version}}

> Si el producto no usa aprendizaje automático, marca todos los campos como NO APLICA con su motivo.

## 1. Modelo y variables

[[PENDIENTE COM31.arquitectura]]

## 2. Entrenamiento

[[PENDIENTE COM31.entrenamiento]]

## 3. Rendimiento técnico (conjunto de prueba)

[[PENDIENTE COM31.rendimiento]]

## 4. Rendimiento por subgrupos

[[PENDIENTE COM31.subgrupos]]

## 5. Umbral y presentación de la salida

[[PENDIENTE COM31.umbral]]

## 6. Interpretabilidad

[[PENDIENTE COM31.explicabilidad]]

## 7. Limitaciones

[[PENDIENTE COM31.limitaciones]]

El modelo en producción está bloqueado e identificado por versión (COM-24). Todo reentrenamiento se tramita como cambio (PR-02, PR-13).

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
