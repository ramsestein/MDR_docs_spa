---
id: COM-01
titulo: Descripción general del producto y de su uso
capa: comunicacion
prioridad: 1
se_presenta_aemps: true
requisitos: [RD-9.8, AEMPS-12-B, AEMPS-5.3, MDR-5.5-f]
campos:
  - id: COM01.descripcion
    pregunta: "Describe el producto: qué hace, qué datos recibe, qué salida produce y cómo la ve el usuario."
    obligatorio: true
    evidencias: [memoria del proyecto, README, capturas de pantalla, protocolo]
  - id: COM01.principio_funcionamiento
    pregunta: "¿Cuál es su principio de funcionamiento (reglas, modelo estadístico, aprendizaje automático, tipo de modelo)?"
    obligatorio: true
    evidencias: [documentación técnica, artículo]
  - id: COM01.flujo_clinico
    pregunta: "¿En qué momento del proceso asistencial se usa, quién lo usa y qué hace con la salida?"
    obligatorio: true
    evidencias: [protocolo clínico, diagrama de flujo]
  - id: COM01.justificacion_fabricacion
    pregunta: "¿Por qué el hospital fabrica este producto (necesidad clínica que resuelve)? Resumen; el detalle va en COM-02."
    obligatorio: true
    evidencias: []
  - id: COM01.fabricacion
    pregunta: "¿Cómo se 'fabrica' (desarrolla, valida, despliega y mantiene)? Resumen del proceso y de dónde corre en producción."
    obligatorio: true
    evidencias: [COM-20, COM-24]
  - id: COM01.modificacion
    pregunta: "¿Cómo se gestionarán las modificaciones y nuevas versiones?"
    obligatorio: true
    evidencias: [PR-02]
  - id: COM01.accesorios
    pregunta: "¿Funciona junto a otros productos o sistemas (HCE, monitores, PACS)? ¿Tiene accesorios?"
    obligatorio: true
    evidencias: []
---

# Descripción general del producto *in house* y de su uso

**Hospital:** {{hospital.nombre}} · **Servicio:** {{comunicacion.servicio}}
**Producto:** {{producto.nombre}} · **Versión:** {{producto.version}} · **Referencia:** {{producto.identificador}}
**Tipo:** {{producto.tipo}} · **Clase:** {{producto.clase}} ({{producto.regla_clasificacion}})

## 1. Finalidad prevista

{{producto.finalidad_prevista}}

- **Indicaciones:** {{producto.indicaciones}}
- **Contraindicaciones o limitaciones:** {{producto.contraindicaciones}}
- **Grupo de pacientes:** {{producto.grupo_pacientes}}
- **Usuarios previstos:** {{producto.usuarios_previstos}}
- **Entorno de uso:** {{producto.entorno_uso}}

## 2. Descripción del producto

[[PENDIENTE COM01.descripcion]]

## 3. Principio de funcionamiento

[[PENDIENTE COM01.principio_funcionamiento]]

## 4. Uso en el proceso asistencial

[[PENDIENTE COM01.flujo_clinico]]

## 5. Justificación de la fabricación y uso

[[PENDIENTE COM01.justificacion_fabricacion]]

## 6. Fabricación (desarrollo, validación, despliegue y mantenimiento)

[[PENDIENTE COM01.fabricacion]]

Todo el proceso lo realiza {{hospital.entidad_juridica}}, sin subcontratación (RD 192/2023 art. 9.4).

## 7. Modificaciones

[[PENDIENTE COM01.modificacion]]

## 8. Interacción con otros productos y sistemas

[[PENDIENTE COM01.accesorios]]

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
