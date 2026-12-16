---
id: COM-13
titulo: Análisis y control de riesgos
capa: comunicacion
prioridad: 2
se_presenta_aemps: false
requisitos: [SGC-e, MDR-ANEXO-I, AEMPS-5.2, ISOTS24971-2, ISO13485-7.1, ISO14971-5.3, ISO14971-5.4-5.5, ISO14971-6, ISO14971-7.1, ISO14971-7.2, ISO14971-7.3-7.4, ISO14971-7.5-7.6, IEC62304-7.1, IEC62304-7.2-7.3]
campos:
  - id: COM13.peligros
    cubre: [ISO13485-7.1, ISO14971-5.4-5.5, ISO14971-6, ISO14971-7.3-7.4, IEC62304-7.1]
    pregunta: "Completa la tabla de peligros. Como mínimo: falso negativo, falso positivo, datos de entrada erróneos o ausentes, paciente equivocado, deriva, sesgo de automatización, uso fuera de finalidad, caída del sistema y ciberseguridad. ¿Hay un análisis de riesgos existente que pueda subir?"
    obligatorio: true
    evidencias: [análisis de riesgos existente, FMEA]
  - id: COM13.riesgos_ml
    cubre: [ISO14971-5.4-5.5]
    pregunta: "Si el producto usa ML: ¿se han analizado los riesgos específicos de ISO/TS 24971-2 (calidad y representatividad de datos, errores de etiquetado, sobreajuste, cambio de distribución, sesgo, falta de interpretabilidad, interacción humano-IA, reentrenamiento)? Si no usa ML, marca NO APLICA."
    obligatorio: true
    evidencias: [COM-30, COM-31, COM-32]
  - id: COM13.verificacion_controles
    cubre: [ISO14971-7.2, IEC62304-7.2-7.3]
    pregunta: "¿Cómo se ha verificado que cada medida de control funciona (prueba, validación, evaluación de usabilidad)?"
    obligatorio: true
    evidencias: [COM-23, COM-41, COM-50]
  - id: COM13.caracteristicas_seguridad
    cubre: [ISO14971-5.3]
    pregunta: "¿Qué características del producto pueden afectar a la seguridad (ISO 14971 §5.3; ISO/TR 24971 anexo A)? Por ejemplo: qué datos usa y de dónde, en qué momento se usa la salida, quién la ve, de qué sistemas depende, qué grado de autonomía tiene, qué pasa si no está disponible."
    obligatorio: true
    evidencias: []
  - id: COM13.opciones_control
    cubre: [ISO14971-7.1]
    pregunta: "Para cada riesgo que requiere control: ¿se ha seguido el orden de prioridad de ISO 14971 §7.1 (primero diseño intrínsecamente seguro, después medidas de protección, por último información para la seguridad)? Justifica cuando se use solo información."
    obligatorio: true
    evidencias: []
  - id: COM13.riesgos_derivados
    cubre: [ISO14971-7.5-7.6]
    pregunta: "¿Alguna medida de control introduce riesgos nuevos (p. ej. más alertas y fatiga de alertas, retrasos, dependencia de otro sistema)? ¿Se han considerado todas las situaciones peligrosas identificadas y está completa la trazabilidad peligro → medida → verificación (ISO 14971 §7.5-7.6)?"
    obligatorio: true
    evidencias: []
---

# Análisis y control de riesgos

**Producto:** {{producto.nombre}} v{{producto.version}}

## 1. Tabla de riesgos

### 1.1 Características relacionadas con la seguridad (ISO 14971 §5.3)

[[PENDIENTE COM13.caracteristicas_seguridad]]

### 1.2 Peligros, estimación, evaluación, control y riesgo residual (ISO 14971 §5.4-7.3)

[[PENDIENTE COM13.peligros]]

| ID | Peligro / secuencia de sucesos | Daño | Sev. | Prob. inicial | Riesgo inicial | Medidas de control (diseño / protección / información) | Prob. residual | Riesgo residual | Verificación del control |
|---|---|---|---|---|---|---|---|---|---|
| R01 | Falso negativo: la salida no avisa de un paciente que desarrolla la condición | | | | | | | | |
| R02 | Falso positivo: alerta en un paciente que no la desarrollará | | | | | | | | |
| R03 | Datos de entrada ausentes, erróneos o desactualizados | | | | | | | | |
| R04 | Salida asociada al paciente equivocado | | | | | | | | |
| R05 | Deriva del rendimiento por cambios en la población, la práctica o los sistemas de origen | | | | | | | | |
| R06 | Sesgo de automatización: menor vigilancia de pacientes sin alerta | | | | | | | | |
| R07 | Uso fuera de la finalidad (otra población o servicio, uso para desescalar) | | | | | | | | |
| R08 | Indisponibilidad o fallo de integración no detectado | | | | | | | | |
| R09 | Acceso no autorizado o manipulación (ciberseguridad) | | | | | | | | |
| R10 | Rendimiento inferior en un subgrupo de pacientes | | | | | | | | |
| R11 | Fallo o cambio de versión de un SOUP o modelo de terceros (IEC 62304 §7.1.2) | | | | | | | | |
| R12 | Introducción de defectos al modificar el software (IEC 62304 §7.4) | | | | | | | | |

## 2. Riesgos específicos de aprendizaje automático (ISO/TS 24971-2)

[[PENDIENTE COM13.riesgos_ml]]

| ID | Origen ML | Ejemplo de secuencia | Medida de control típica |
|---|---|---|---|
| ML01 | Datos no representativos o con sesgo de selección | Rendimiento peor en una subpoblación infrarrepresentada | Análisis de representatividad (COM-30), rendimiento por subgrupos (COM-31), limitaciones en las IFU |
| ML02 | Errores o inconsistencia en el etiquetado | El modelo aprende una definición de resultado incorrecta | Protocolo de etiquetado, concordancia entre etiquetadores |
| ML03 | Fuga de información o sobreajuste | Rendimiento sobreestimado en el desarrollo | Partición por paciente o temporal, validación externa |
| ML04 | Cambio de distribución (deriva de datos o de concepto) | Degradación silenciosa en uso | Seguimiento de entradas y rendimiento (COM-60) |
| ML05 | Entradas fuera de dominio | Salida sin sentido aparente | Detección de entradas fuera de rango, aviso al usuario |
| ML06 | Interpretabilidad insuficiente | El usuario no puede detectar salidas erróneas | Explicaciones, incertidumbre, formación |
| ML07 | Confianza excesiva o insuficiente del usuario | Sesgo de automatización o alertas ignoradas | Diseño de la interfaz, evaluación humano-IA (COM-50) |
| ML08 | Reentrenamiento no controlado | Cambio de comportamiento no validado | Modelo bloqueado; reentrenamiento como cambio (PR-02) |

## 3. Verificación de las medidas de control

[[PENDIENTE COM13.verificacion_controles]]

## 4. Opciones de control y su prioridad (ISO 14971 §7.1)

[[PENDIENTE COM13.opciones_control]]

## 5. Riesgos derivados de las medidas y completitud del control (ISO 14971 §7.5-7.6)

[[PENDIENTE COM13.riesgos_derivados]]

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
