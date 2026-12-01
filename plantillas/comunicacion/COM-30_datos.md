---
id: COM-30
titulo: Datos de desarrollo y validación (datasheet)
capa: comunicacion
prioridad: 2
se_presenta_aemps: false
solo_ia: true
requisitos: [SGC-g, AEMPS-5.3, RGPD-25-32, GMLP-3, GMLP-4, GMLP-5]
campos:
  - id: COM30.origen
    pregunta: "¿De dónde salen los datos (sistemas, periodo, centros) y con qué base jurídica y aprobación (CEIm, protección de datos)?"
    obligatorio: true
    evidencias: [protocolo, dictamen CEIm, EIPD]
  - id: COM30.seleccion
    pregunta: "¿Qué criterios de inclusión y exclusión se aplicaron? ¿Cuántos pacientes o episodios quedan en cada paso (diagrama de flujo)?"
    obligatorio: true
    evidencias: [diagrama de flujo de la cohorte]
  - id: COM30.etiquetado
    pregunta: "¿Cómo se define y obtiene la variable de resultado (definición clínica, ventana temporal, quién etiqueta, concordancia)?"
    obligatorio: true
    evidencias: []
  - id: COM30.particion
    pregunta: "¿Cómo se separan entrenamiento, validación y prueba (temporal, por paciente, externa)? ¿Hay riesgo de fuga de información?"
    obligatorio: true
    evidencias: []
  - id: COM30.representatividad
    pregunta: "¿Es representativa la muestra de la población prevista? Distribución por sexo, edad y otros subgrupos relevantes, y valores ausentes."
    obligatorio: true
    evidencias: [tabla 1]
  - id: COM30.calidad
    pregunta: "¿Qué controles de calidad de datos se hicieron (valores imposibles, duplicados, sincronización temporal)?"
    obligatorio: true
    evidencias: []
---

# Datos de desarrollo y validación

**Producto:** {{producto.nombre}} v{{producto.version}} · Usa IA: {{producto.usa_ia}}

> Si el producto no usa aprendizaje automático, marca todos los campos como `[[NO APLICA …: software determinista sin entrenamiento]]`.

## 1. Origen y base jurídica

[[PENDIENTE COM30.origen]]

## 2. Selección de la cohorte

[[PENDIENTE COM30.seleccion]]

## 3. Variable de resultado y etiquetado

[[PENDIENTE COM30.etiquetado]]

## 4. Partición de los datos

[[PENDIENTE COM30.particion]]

## 5. Representatividad

[[PENDIENTE COM30.representatividad]]

## 6. Calidad de los datos

[[PENDIENTE COM30.calidad]]

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
