---
id: COM-32
titulo: Autoevaluación de buenas prácticas de aprendizaje automático (GMLP)
capa: comunicacion
prioridad: 2
se_presenta_aemps: false
solo_ia: true
requisitos: [GMLP-1, GMLP-2, GMLP-3, GMLP-4, GMLP-5, GMLP-6, GMLP-7, GMLP-8, GMLP-9, GMLP-10, SGC-g]
campos:
  - id: COM32.p1
    pregunta: "GMLP 1: ¿qué perfiles (clínico, ciencia de datos, ingeniería, calidad, seguridad) han participado en cada fase?"
    obligatorio: true
    evidencias: [COM-00 equipo]
  - id: COM32.p2
    pregunta: "GMLP 2: ¿se aplican buenas prácticas de ingeniería de software y seguridad? (resumen y remisión a COM-20 a COM-25 y COM-51)"
    obligatorio: true
    evidencias: []
  - id: COM32.p3
    pregunta: "GMLP 3: ¿los datos y participantes representan a la población prevista (edad, sexo, gravedad, otros factores relevantes)?"
    obligatorio: true
    evidencias: [COM-30]
  - id: COM32.p4
    pregunta: "GMLP 4: ¿los conjuntos de entrenamiento y de prueba son independientes (pacientes, centros, periodos)?"
    obligatorio: true
    evidencias: [COM-30]
  - id: COM32.p5
    pregunta: "GMLP 5: ¿cómo se construyó la referencia (gold standard) y por qué es el mejor método disponible?"
    obligatorio: true
    evidencias: [COM-30]
  - id: COM32.p6
    pregunta: "GMLP 6: ¿el diseño del modelo se ajusta a los datos disponibles y al uso previsto, y mitiga riesgos conocidos (sobreajuste, degradación, ataques)?"
    obligatorio: true
    evidencias: [COM-31]
  - id: COM32.p7
    pregunta: "GMLP 7: ¿se ha considerado el rendimiento del equipo humano-IA en el uso real?"
    obligatorio: true
    evidencias: [COM-41, COM-50]
  - id: COM32.p8
    pregunta: "GMLP 8: ¿las pruebas demuestran el rendimiento en condiciones clínicamente relevantes, independientes de los datos de entrenamiento?"
    obligatorio: true
    evidencias: [COM-41]
  - id: COM32.p9
    pregunta: "GMLP 9: ¿los usuarios reciben información clara sobre uso previsto, rendimiento por subgrupos, datos de entrenamiento, limitaciones e interpretación?"
    obligatorio: true
    evidencias: [COM-52]
  - id: COM32.p10
    pregunta: "GMLP 10: ¿se vigila el rendimiento del modelo desplegado y se gestionan los riesgos del reentrenamiento?"
    obligatorio: true
    evidencias: [COM-60, PR-13]
---

# Autoevaluación de buenas prácticas de aprendizaje automático

**Producto:** {{producto.nombre}} v{{producto.version}} · Usa IA: {{producto.usa_ia}}

Referencias: IMDRF/AIML WG/N88 FINAL:2025 (10 principios GMLP). Como complemento, el cuestionario de Team-NB e IG-NB sobre IA en productos sanitarios (v1, 2024) recoge lo que preguntan los organismos notificados. Aunque un producto in-house no pasa por ellos, conviene responderlo como autoevaluación.

> Si el producto no usa aprendizaje automático, marca todos los campos NO APLICA con su motivo.

| Principio | Evidencia y documento |
|---|---|
| 1. Experiencia multidisciplinar en todo el ciclo de vida | [[PENDIENTE COM32.p1]] |
| 2. Buenas prácticas de ingeniería de software y seguridad | [[PENDIENTE COM32.p2]] |
| 3. Datos representativos de la población prevista | [[PENDIENTE COM32.p3]] |
| 4. Entrenamiento independiente de la prueba | [[PENDIENTE COM32.p4]] |
| 5. Referencia basada en los mejores métodos disponibles | [[PENDIENTE COM32.p5]] |
| 6. Modelo adaptado a los datos y al uso previsto | [[PENDIENTE COM32.p6]] |
| 7. Rendimiento del equipo humano-IA | [[PENDIENTE COM32.p7]] |
| 8. Pruebas en condiciones clínicamente relevantes | [[PENDIENTE COM32.p8]] |
| 9. Información clara para los usuarios | [[PENDIENTE COM32.p9]] |
| 10. Seguimiento del modelo desplegado y gestión del reentrenamiento | [[PENDIENTE COM32.p10]] |

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
