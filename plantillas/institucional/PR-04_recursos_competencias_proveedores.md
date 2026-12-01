---
id: PR-04
titulo: Recursos, competencias y control de proveedores
capa: institucional
prioridad: 2
se_presenta_aemps: false
requisitos: [SGC-d, RD-9.4, AEMPS-5.1, AEMPS-5.2, AIA-4, ISO13485-6, ISO13485-7.4, ISO13485-4.1]
campos:
  - id: PR04.perfiles
    pregunta: "¿Qué perfiles intervienen (desarrollo, ciencia de datos, clínicos, calidad, seguridad) y qué competencia mínima se exige a cada uno?"
    obligatorio: true
    evidencias: [descripciones de puesto, CV]
  - id: PR04.formacion
    pregunta: "¿Qué formación reciben el equipo y los usuarios clínicos (incluida la alfabetización en IA del art. 4 del AI Act)? ¿Cómo se registra?"
    obligatorio: true
    evidencias: [plan de formación]
  - id: PR04.infraestructura
    pregunta: "¿Qué infraestructura soporta el desarrollo y la producción (servidores, nube, entornos separados, copias de seguridad)?"
    obligatorio: true
    evidencias: [documentación de sistemas]
  - id: PR04.proveedores
    pregunta: "¿Qué proveedores intervienen (nube, librerías, modelos preentrenados, servicios de etiquetado)? ¿Cómo se seleccionan y evalúan?"
    obligatorio: true
    evidencias: [contratos, listado de proveedores]
  - id: PR04.validacion_herramientas
    pregunta: "¿Qué herramientas de software se usan para desarrollar, probar, entrenar, desplegar o gestionar la calidad (CI/CD, frameworks de ML, registro de experimentos, gestor documental)? ¿Cómo se validan para su uso previsto, con un esfuerzo proporcional al riesgo (ISO 13485 §4.1.6 y §7.5.6)?"
    obligatorio: true
    evidencias: [inventario de herramientas, informes de validación]
  - id: PR04.frontera_subcontratacion
    pregunta: "¿Algún tercero diseña, desarrolla, entrena o valida el producto? (Si es así, puede ser subcontratación prohibida.)"
    obligatorio: true
    evidencias: [convenios, contratos de colaboración]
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

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
