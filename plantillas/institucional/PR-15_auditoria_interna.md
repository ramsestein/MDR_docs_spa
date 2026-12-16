---
id: PR-15
titulo: Auditoría interna del sistema de gestión de la calidad
capa: institucional
prioridad: 2
se_presenta_aemps: false
requisitos: [SGC-m, ISO13485-8.2.4]
campos:
  - id: PR15.programa
    cubre: [ISO13485-8.2.4]
    pregunta: "¿Con qué frecuencia se audita el SGC y cómo se decide qué procesos se auditan con más profundidad (riesgo para el paciente, resultados de auditorías anteriores, cambios, incidentes)? Todo el SGC debe quedar cubierto en un ciclo de, como mucho, tres años."
    obligatorio: true
    evidencias: [programa de auditorías]
  - id: PR15.auditores
    cubre: [ISO13485-8.2.4]
    pregunta: "¿Quién audita, con qué competencia (ISO 13485, software sanitario, técnicas de auditoría) y cómo se garantiza que nadie audita su propio trabajo? Opciones: unidad de calidad del hospital, otra unidad, auditoría cruzada con otro hospital o auditor externo."
    obligatorio: true
    evidencias: [currículum o formación de los auditores, declaración de independencia]
  - id: PR15.seguimiento
    cubre: [ISO13485-8.2.4]
    pregunta: "¿Quién responde a las no conformidades, en qué plazo, y quién verifica que las acciones correctivas se implantaron y fueron eficaces?"
    obligatorio: true
    evidencias: []
---

# PR-15 · Auditoría interna del sistema de gestión de la calidad

<!-- cubre: ISO13485-8.2.4 -->

## 1. Objeto

Determinar, a intervalos planificados, si el SGC cumple lo planificado, los requisitos de ISO 13485 tomada como referencia y los requisitos regulatorios aplicables (MDR art. 5.5 y RD 192/2023), y si se implanta y mantiene con eficacia.

## 2. Programa de auditorías

[[PENDIENTE PR15.programa]]

El programa se registra en REG-09 y se revisa tras cada auditoría y en la revisión por la dirección (PR-03).

## 3. Auditores e independencia

[[PENDIENTE PR15.auditores]]

Regla: **ningún auditor audita su propio trabajo**. La unidad que desarrolla los productos no se audita a sí misma.

El simulacro de auditoría que genera `mdr.py autoauditoria` ayuda a preparar la auditoría, pero no la sustituye: no la hace una persona independiente ni comprueba los registros sobre el terreno.

## 4. Realización

Se sigue la guía ISO 19011 (comprobar la edición vigente):

1. **Plan** (REG-09): objetivo, alcance, criterios, auditados, fechas. Se envía a los auditados con antelación.
2. **Reunión de apertura**: alcance, método (la auditoría trabaja por muestreo) y criterios de clasificación de hallazgos.
3. **Recogida de evidencias**: entrevistas, revisión de documentos y registros, observación. Se recomienda un **trazado vertical** de un producto: de la necesidad clínica y los requisitos a la liberación, el seguimiento en uso y las reclamaciones.
4. **Hallazgos**: cada uno se escribe como situación, requisito y evidencia objetiva, sin opiniones, y se confirma con el auditado antes del cierre (sin sorpresas).
5. **Reunión de cierre e informe** (REG-10).

## 5. Clasificación de los hallazgos

| Clase | Criterio |
|---|---|
| No conformidad mayor | Ausencia de un requisito del sistema, ruptura total de un proceso o fallo sistemático (se repite en la muestra) |
| No conformidad menor | Fallo aislado o implantación incompleta en un proceso que por lo demás funciona |
| Oportunidad de mejora | No incumple ningún requisito |

Pregunta guía: ¿es el sistema o es un mal día? El tamaño de la muestra decide.

## 6. Seguimiento

[[PENDIENTE PR15.seguimiento]]

Las no conformidades se tratan como CAPA (PR-11). Una acción que solo consista en "formar al personal" no se acepta si la causa es un control que falta.

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
