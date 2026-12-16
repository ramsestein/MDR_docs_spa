---
id: COM-22
titulo: Arquitectura del software, entorno de ejecución y SOUP
capa: comunicacion
prioridad: 2
se_presenta_aemps: false
requisitos: [SGC-g, SGC-d, AEMPS-5.1, AEMPS-5.2, MDR-ANEXO-I, IEC62304-5.3, IEC62304-5.4-5.5, IEC81001-5-1-REL, ISO13485-7.4.3, ISO13485-7.5.3]
campos:
  - id: COM22.arquitectura
    pregunta: "Describe la arquitectura: componentes, flujo de datos desde la fuente (HCE, monitores…) hasta la presentación al usuario. ¿Hay un diagrama?"
    obligatorio: true
    evidencias: [diagrama de arquitectura]
  - id: COM22.entorno
    cubre: [ISO13485-7.5.3]
    pregunta: "¿Dónde y cómo corre en producción (servidor, contenedor, nube y región), con qué requisitos mínimos de hardware y red?"
    obligatorio: true
    evidencias: [documentación de despliegue]
  - id: COM22.diseno_detallado
    pregunta: "Solo para clase de seguridad C (IEC 62304 §5.4): ¿dónde está el diseño detallado de cada unidad de software? Si la clase es A o B, márcalo NO APLICA con la clase."
    obligatorio: true
    evidencias: [documentación de diseño]
  - id: COM22.soup
    cubre: [ISO13485-7.4.3]
    pregunta: "Lista de SOUP: librerías, frameworks, modelos preentrenados y servicios de terceros, con versión, función y riesgo asociado. (Puede salir del fichero de dependencias.)"
    obligatorio: true
    evidencias: [requirements.txt, package.json, SBOM]
---

# Arquitectura, entorno de ejecución y SOUP

**Producto:** {{producto.nombre}} v{{producto.version}}

## 1. Arquitectura

[[PENDIENTE COM22.arquitectura]]

## 2. Entorno de ejecución (instalación)

[[PENDIENTE COM22.entorno]]

Datos institucionales: {{infraestructura.ubicacion_produccion}}; integración: {{infraestructura.integracion_his}}.

## 3. Diseño detallado (clase C)

[[PENDIENTE COM22.diseno_detallado]]

## 4. Software de procedencia desconocida (SOUP), componentes de terceros y SBOM

[[PENDIENTE COM22.soup]]

La lista se mantiene también en formato legible por máquina (SBOM, p. ej. CycloneDX o SPDX) para la gestión de vulnerabilidades (COM-25, COM-51).

| Componente | Versión | Función | Proveedor o licencia | Requisitos y riesgos conocidos | Evaluación (REG-06) |
|---|---|---|---|---|---|
| | | | | | |

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
