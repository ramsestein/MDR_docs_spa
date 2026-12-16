---
id: PR-04
titulo: Recursos, competencias y control de proveedores
capa: institucional
prioridad: 2
se_presenta_aemps: false
requisitos: [SGC-d, RD-9.4, AEMPS-5.1, AEMPS-5.2, AIA-4, ISO13485-4.1.5, ISO13485-4.1.6, ISO13485-6.1, ISO13485-6.2, ISO13485-6.3, ISO13485-6.4.1, ISO13485-7.4.1, ISO13485-7.4.2, ISO13485-7.4.3, ISO13485-7.5.6, ISO13485-7.5.11, ISO13485-7.6]
campos:
  - id: PR04.perfiles
    cubre: [ISO13485-6.1, ISO13485-6.2]
    pregunta: "¿Qué perfiles intervienen (desarrollo, ciencia de datos, clínicos, calidad, seguridad) y qué competencia mínima se exige a cada uno?"
    obligatorio: true
    evidencias: [descripciones de puesto, CV]
  - id: PR04.formacion
    cubre: [ISO13485-6.2]
    pregunta: "¿Qué formación reciben el equipo y los usuarios clínicos (incluida la alfabetización en IA del art. 4 del AI Act)? ¿Cómo se registra y cómo se evalúa que fue eficaz, con un rigor proporcional al riesgo del trabajo (ISO 13485 §6.2)?"
    obligatorio: true
    evidencias: [plan de formación]
  - id: PR04.infraestructura
    cubre: [ISO13485-6.3, ISO13485-6.4.1, ISO13485-7.5.11]
    pregunta: "¿Qué infraestructura soporta el desarrollo y la producción (servidores, nube, entornos separados, copias de seguridad)? ¿Cómo se evita desplegar una versión equivocada o mezclar entornos, y qué mantenimiento se hace (parches, copias, integridad de los artefactos liberados)?"
    obligatorio: true
    evidencias: [documentación de sistemas]
  - id: PR04.proveedores
    cubre: [ISO13485-7.4.1]
    pregunta: "¿Qué proveedores intervienen (nube, librerías, modelos preentrenados, servicios de etiquetado)? ¿Cómo se seleccionan y evalúan?"
    obligatorio: true
    evidencias: [contratos, listado de proveedores]
  - id: PR04.validacion_herramientas
    cubre: [ISO13485-4.1.6, ISO13485-7.5.6, ISO13485-7.6]
    pregunta: "¿Qué herramientas de software se usan para desarrollar, probar, entrenar, desplegar, medir el rendimiento en uso o gestionar la calidad (CI/CD, frameworks de ML, registro de experimentos, scripts de métricas, gestor documental)? ¿Cómo se validan para su uso previsto, con un esfuerzo proporcional al riesgo, y cuándo se revalidan (ISO 13485 §4.1.6, §7.5.6 y §7.6)? Inventario en REG-12."
    obligatorio: true
    evidencias: [inventario de herramientas, informes de validación]
  - id: PR04.frontera_subcontratacion
    cubre: [ISO13485-4.1.5]
    pregunta: "¿Algún tercero diseña, desarrolla, entrena o valida el producto? (Si es así, puede ser subcontratación prohibida.)"
    obligatorio: true
    evidencias: [convenios, contratos de colaboración]
  - id: PR04.acuerdos_proveedores
    cubre: [ISO13485-7.4.2, ISO13485-4.1.5]
    pregunta: "Para los proveedores críticos (nube, APIs de modelos, servicios de etiquetado): ¿hay un acuerdo escrito con los requisitos de calidad y seguridad y con la obligación de notificar los cambios antes de aplicarlos (ISO 13485 §7.4.2)?"
    obligatorio: true
    evidencias: [contratos, acuerdos de nivel de servicio]
  - id: PR04.verificacion_compras
    cubre: [ISO13485-7.4.3]
    pregunta: "¿Cómo se verifica lo que se incorpora de terceros (librerías, modelos preentrenados, datasets) antes de usarlo: versión, integridad, licencia, pruebas (ISO 13485 §7.4.3)?"
    obligatorio: true
    evidencias: []
  - id: PR04.interfaces_internas
    cubre: [ISO13485-4.1.5]
    pregunta: "¿Qué otras unidades de la misma entidad jurídica intervienen (sistemas de información, almacén de datos, seguridad) y dónde están escritas sus responsabilidades y su interfaz con la unidad de desarrollo? No es subcontratación si es la misma entidad (RD 192/2023 art. 9.4), pero las responsabilidades deben constar por escrito."
    obligatorio: true
    evidencias: [acuerdo de interfaz, RACI]
---

# PR-04 · Recursos, competencias y control de proveedores

## 1. Competencias

[[PENDIENTE PR04.perfiles]]

## 2. Formación

[[PENDIENTE PR04.formacion]]

Registro: REG-05.

## 3. Infraestructura (equivale a la "instalación" del apdo. 5.1 de la instrucción AEMPS)

[[PENDIENTE PR04.infraestructura]]

Datos de la ficha: entornos: {{infraestructura.entornos}} · producción: {{infraestructura.ubicacion_produccion}} · integración: {{infraestructura.integracion_his}}.

## 4. Proveedores

[[PENDIENTE PR04.proveedores]]

Cada proveedor crítico se evalúa antes de usarlo y se reevalúa periódicamente (REG-06). Los componentes de software de terceros se gestionan además como SOUP en COM-22.

## 5. Validación de herramientas de software (ISO 13485 §4.1.6 y §7.5.6)

[[PENDIENTE PR04.validacion_herramientas]]

Inventario mínimo: herramienta, versión, uso, impacto en la calidad o la seguridad del producto, método de validación (p. ej. pruebas de aceptación, uso extendido con evidencia, verificación de salidas), fecha y responsable. Referencia útil: ISO/TR 80002-2.

## 6. Frontera con la subcontratación (RD 192/2023 art. 9.4)

[[PENDIENTE PR04.frontera_subcontratacion]]

Criterio de trabajo:

- **Proveedor (permitido):** suministra componentes o servicios genéricos, como alojamiento en la nube, librerías de código abierto, un modelo base preentrenado o licencias.
- **Subcontratista de fabricación (prohibido):** otra entidad jurídica diseña, desarrolla, entrena, valida o libera el producto, o una parte con función clínica.

Ante la duda, consultar a la AEMPS antes de comunicar.

## 7. Acuerdos con proveedores críticos (ISO 13485 §7.4.2)

[[PENDIENTE PR04.acuerdos_proveedores]]

## 8. Verificación de lo que se incorpora de terceros (ISO 13485 §7.4.3)

[[PENDIENTE PR04.verificacion_compras]]

## 9. Interfaces con otras unidades del hospital

[[PENDIENTE PR04.interfaces_internas]]

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
