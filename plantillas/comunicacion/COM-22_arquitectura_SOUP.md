---
id: COM-22
titulo: Arquitectura del software, entorno de ejecución y SOUP
capa: comunicacion
prioridad: 2
se_presenta_aemps: false
requisitos: [SGC-g, SGC-d, AEMPS-5.1, AEMPS-5.2, MDR-ANEXO-I]
campos:
  - id: COM22.arquitectura
    pregunta: "Describe la arquitectura: componentes, flujo de datos desde la fuente (HCE, monitores…) hasta la presentación al usuario. ¿Hay un diagrama?"
    obligatorio: true
    evidencias: [diagrama de arquitectura]
  - id: COM22.entorno
    pregunta: "¿Dónde y cómo corre en producción (servidor, contenedor, nube y región), con qué requisitos mínimos de hardware y red?"
    obligatorio: true
    evidencias: [documentación de despliegue]
  - id: COM22.soup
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

## 3. Software de procedencia desconocida (SOUP) y componentes de terceros

[[PENDIENTE COM22.soup]]

| Componente | Versión | Función | Proveedor o licencia | Requisitos y riesgos conocidos | Evaluación (REG-06) |
|---|---|---|---|---|---|
| | | | | | |

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
