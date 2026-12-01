---
id: COM-42
titulo: Lista de comprobación de la comunicación de resultados (TRIPOD+AI / DECIDE-AI)
capa: comunicacion
prioridad: 2
se_presenta_aemps: false
requisitos: [REP-TRIPOD-AI, REP-DECIDE-AI, SGC-f]
campos:
  - id: COM42.guia
    pregunta: "¿Qué guías de comunicación aplican a la evidencia del producto? TRIPOD+AI si es un modelo predictivo diagnóstico o pronóstico (con regresión o ML); DECIDE-AI si hay evaluación clínica temprana en vivo; SPIRIT-AI/CONSORT-AI si hay ensayo de impacto. Si es software determinista sin estudio de predicción, justifica que no aplica."
    obligatorio: true
    evidencias: []
  - id: COM42.tripod
    pregunta: "TRIPOD+AI: ¿cubren COM-30, COM-31, COM-40 y COM-41 (o el artículo o informe asociado) los dominios de la tabla? Indica dónde está cada uno o qué falta."
    obligatorio: true
    evidencias: [artículo, informe estadístico, checklist TRIPOD+AI cumplimentado]
  - id: COM42.decide
    pregunta: "DECIDE-AI (si aplica): ¿se documentan la implementación en el flujo, los factores humanos, los errores y daños, y los cambios hechos durante el estudio?"
    obligatorio: false
    evidencias: [informe del estudio piloto o en modo silencioso]
---

# Lista de comprobación de la comunicación de resultados

**Producto:** {{producto.nombre}} v{{producto.version}}

Estas guías no son normas regulatorias, pero un expediente que las cumple deja la evidencia completa y evaluable. Es lo mismo que pide la AEMPS en el apartado 5.3 (datos preclínicos y clínicos).

## 1. Guías aplicables

[[PENDIENTE COM42.guia]]

## 2. TRIPOD+AI (Collins et al., BMJ 2024; 27 ítems)

[[PENDIENTE COM42.tripod]]

| Dominio de TRIPOD+AI | Dónde está en el expediente | ¿Completo? |
|---|---|---|
| Título y resumen (identificar estudio de predicción, IA, población y resultado) | | |
| Introducción: contexto, objetivos, desarrollo o validación | COM-40 | |
| Fuentes de datos, participantes, fechas, ámbito | COM-30 | |
| Preparación de datos y calidad | COM-30 | |
| Resultado: definición, momento, cegamiento | COM-30 | |
| Predictores: definición, momento de medida, ausentes | COM-30, COM-31 | |
| Tamaño muestral y justificación | COM-40 | |
| Métodos de análisis: tipo de modelo, entrenamiento, ajuste de hiperparámetros, validación interna | COM-31 | |
| Evaluación: discriminación, calibración, utilidad clínica, incertidumbre | COM-31, COM-41 | |
| Equidad: rendimiento por subgrupos | COM-31, COM-41 | |
| Apertura: disponibilidad de datos, código y protocolo | | |
| Implicación de pacientes y público | | |
| Resultados: diagrama de flujo, características, rendimiento | COM-41 | |
| Discusión: interpretación, limitaciones, uso previsto | COM-41, COM-52 | |

## 3. DECIDE-AI (si aplica)

[[PENDIENTE COM42.decide]]

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
