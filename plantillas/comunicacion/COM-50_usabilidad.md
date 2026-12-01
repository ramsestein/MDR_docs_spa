---
id: COM-50
titulo: Expediente de ingeniería de usabilidad
capa: comunicacion
prioridad: 2
se_presenta_aemps: false
requisitos: [MDR-ANEXO-I, SGC-g, SGC-e, IEC62366-1-5.1-5.4, IEC62366-1-5.5-5.7, IEC62366-1-5.8-5.9, GMLP-7]
campos:
  - id: COM50.especificacion_uso
    pregunta: "Especificación de uso (IEC 62366-1 §5.1): finalidad médica, población de pacientes, parte del cuerpo o tipo de dato, perfil de usuarios (formación, experiencia, carga de trabajo), entorno de uso y principio de funcionamiento."
    obligatorio: true
    evidencias: [COM-01, COM-10]
  - id: COM50.caracteristicas_seguridad
    pregunta: "¿Qué características de la interfaz están relacionadas con la seguridad (§5.2)? (p. ej. cómo se muestra el riesgo, umbrales y colores, alertas, identificación del paciente, avisos de datos ausentes)"
    obligatorio: true
    evidencias: [capturas, prototipos]
  - id: COM50.peligros_conocidos
    pregunta: "¿Qué peligros y situaciones peligrosas relacionados con el uso se conocen (§5.3), incluidos los de productos similares y la literatura (sesgo de automatización, fatiga de alertas)?"
    obligatorio: true
    evidencias: [literatura, COM-13]
  - id: COM50.escenarios
    pregunta: "Escenarios de uso relacionados con peligros (§5.4): tareas críticas en las que un error de uso puede causar daño (ver, interpretar, actuar o no actuar)."
    obligatorio: true
    evidencias: [COM-13]
  - id: COM50.especificacion_interfaz
    pregunta: "Especificación de la interfaz de usuario (§5.6): requisitos verificables de la interfaz, incluida la información que se muestra y la formación necesaria."
    obligatorio: true
    evidencias: [especificación de interfaz, COM-21]
  - id: COM50.plan_evaluacion
    pregunta: "Plan de evaluación (§5.5 y §5.7): qué escenarios se evalúan en la evaluación sumativa, con cuántos usuarios representativos, en qué condiciones y con qué criterios."
    obligatorio: true
    evidencias: [plan de pruebas de usabilidad]
  - id: COM50.formativa
    pregunta: "Evaluación formativa (§5.8): ¿qué iteraciones de diseño y pruebas con usuarios se hicieron y qué cambios produjeron?"
    obligatorio: true
    evidencias: [informes formativos]
  - id: COM50.sumativa
    pregunta: "Evaluación sumativa (§5.9): resultados, errores de uso observados, análisis de causa y conclusión sobre si el riesgo residual de uso es aceptable."
    obligatorio: true
    evidencias: [informe sumativo]
  - id: COM50.humano_ia
    pregunta: "Si es IA: ¿se ha evaluado el rendimiento del equipo humano-IA (clínico con la herramienta frente a sin ella) o al menos cómo cambian las decisiones del usuario? (GMLP 7)"
    obligatorio: false
    evidencias: [COM-41, estudio en modo silencioso]
---

# Expediente de ingeniería de usabilidad

**Producto:** {{producto.nombre}} v{{producto.version}} · Referencias: UNE-EN 62366-1 (§5.1-5.9), RGSF 5 y 14.6 del anexo I; GMLP 7.

## 1. Especificación de uso

Usuarios previstos: {{producto.usuarios_previstos}} · Entorno: {{producto.entorno_uso}} · Pacientes: {{producto.grupo_pacientes}}

[[PENDIENTE COM50.especificacion_uso]]

## 2. Características de la interfaz relacionadas con la seguridad

[[PENDIENTE COM50.caracteristicas_seguridad]]

## 3. Peligros conocidos relacionados con el uso

[[PENDIENTE COM50.peligros_conocidos]]

## 4. Escenarios de uso relacionados con peligros

[[PENDIENTE COM50.escenarios]]

## 5. Especificación de la interfaz de usuario

[[PENDIENTE COM50.especificacion_interfaz]]

## 6. Plan de evaluación de la usabilidad

[[PENDIENTE COM50.plan_evaluacion]]

## 7. Evaluación formativa

[[PENDIENTE COM50.formativa]]

## 8. Evaluación sumativa

[[PENDIENTE COM50.sumativa]]

## 9. Rendimiento del equipo humano-IA

[[PENDIENTE COM50.humano_ia]]

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
