---
id: COM-13
titulo: Análisis y control de riesgos
capa: comunicacion
prioridad: 2
se_presenta_aemps: false
requisitos: [SGC-e, MDR-ANEXO-I, AEMPS-5.2]
campos:
  - id: COM13.peligros
    pregunta: "Completa la tabla de peligros. Como mínimo: falso negativo, falso positivo, datos de entrada erróneos o ausentes, paciente equivocado, deriva, sesgo de automatización, uso fuera de finalidad, caída del sistema y ciberseguridad. ¿Hay un análisis de riesgos existente que pueda subir?"
    obligatorio: true
    evidencias: [análisis de riesgos existente, FMEA]
  - id: COM13.verificacion_controles
    pregunta: "¿Cómo se ha verificado que cada medida de control funciona (prueba, validación, evaluación de usabilidad)?"
    obligatorio: true
    evidencias: [COM-23, COM-41, COM-50]
---

# Análisis y control de riesgos

**Producto:** {{producto.nombre}} v{{producto.version}}

## 1. Tabla de riesgos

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

## 2. Verificación de las medidas de control

[[PENDIENTE COM13.verificacion_controles]]

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
