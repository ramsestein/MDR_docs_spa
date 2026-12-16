---
id: COM-25
titulo: Plan de mantenimiento del software y resolución de problemas
capa: comunicacion
prioridad: 2
se_presenta_aemps: false
requisitos: [IEC82304-1-8, IEC81001-5-1-REL, SGC-g, MDR-5.5-h, ISO13485-7.3.9, ISO13485-7.5.4, ISO13485-8.2.1, ISO13485-8.3.4, IEC62304-6.1, IEC62304-6.2, IEC62304-6.3, IEC62304-7.4, IEC62304-9.1-9.4, IEC62304-9.5-9.8]
campos:
  - id: COM25.fuentes_problemas
    cubre: [ISO13485-7.5.4, ISO13485-8.2.1, IEC62304-6.1, IEC62304-9.1-9.4]
    pregunta: "¿Por qué vías llegan los problemas del producto (usuarios, monitorización automática, incidentes, avisos de vulnerabilidad de componentes)? ¿Dónde se registran?"
    obligatorio: true
    evidencias: [gestor de incidencias]
  - id: COM25.evaluacion
    cubre: [ISO13485-7.5.4, IEC62304-6.2, IEC62304-9.1-9.4]
    pregunta: "¿Cómo se evalúa cada problema: si afecta a la seguridad, si es un incidente que hay que notificar (PR-10), qué versiones afecta?"
    obligatorio: true
    evidencias: []
  - id: COM25.modificaciones
    cubre: [ISO13485-8.3.4, ISO13485-7.3.9, IEC62304-6.2, IEC62304-6.3, IEC62304-7.4, IEC62304-9.5-9.8]
    pregunta: "¿Cómo se implementa una modificación (análisis de impacto y de seguridad, gestión de riesgos, verificación y regresión, liberación según PR-07, registro en COM-61) y cómo se verifica que el problema quedó resuelto sin introducir otros (IEC 62304 §6.3, §7.4 y §9.7)?"
    obligatorio: true
    evidencias: [PR-02, PR-07]
  - id: COM25.soup_actualizaciones
    cubre: [IEC62304-6.1]
    pregunta: "¿Cómo se vigilan y actualizan los SOUP, las librerías y el modelo base (avisos de seguridad, fin de soporte, plazos)?"
    obligatorio: true
    evidencias: [SBOM, COM-22]
  - id: COM25.tendencias
    cubre: [IEC62304-9.5-9.8]
    pregunta: "¿Cómo se analizan las tendencias de problemas para detectar fallos sistemáticos?"
    obligatorio: true
    evidencias: []
  - id: COM25.retirada
    pregunta: "¿Cómo se retiraría el producto al final de su vida útil (aviso a usuarios, desactivación, conservación de datos y registros, comunicación de cese a la AEMPS)?"
    obligatorio: true
    evidencias: [PR-09]
---

# Plan de mantenimiento del software y resolución de problemas

**Producto:** {{producto.nombre}} v{{producto.version}} · Referencias: IEC 62304 §6 (mantenimiento), §8 (configuración) y §9 (resolución de problemas); IEC 82304-1 §8; IEC 81001-5-1.

## 1. Fuentes de información sobre problemas

[[PENDIENTE COM25.fuentes_problemas]]

## 2. Evaluación de problemas

[[PENDIENTE COM25.evaluacion]]

## 3. Implementación de modificaciones

[[PENDIENTE COM25.modificaciones]]

## 4. SOUP, librerías y modelos de terceros

[[PENDIENTE COM25.soup_actualizaciones]]

## 5. Análisis de tendencias

[[PENDIENTE COM25.tendencias]]

## 6. Retirada del producto

[[PENDIENTE COM25.retirada]]

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
