---
id: COM-52
titulo: Instrucciones de uso e identificación del producto
capa: comunicacion
prioridad: 2
se_presenta_aemps: false
requisitos: [MDR-ANEXO-I, AEMPS-5.3, AIA-50, IEC82304-1-7, GMLP-9, MDCG2019-16-OPER, ISO13485-7.2.3, ISO13485-7.5.8, ISO14971-8]
campos:
  - id: COM52.identificacion
    cubre: [ISO13485-7.5.8]
    pregunta: "¿Cómo se identifica el producto dentro de la propia aplicación (pantalla 'Acerca de' con nombre, versión, fabricante = hospital, indicación de producto in-house, acceso a las IFU)?"
    obligatorio: true
    evidencias: [captura de pantalla]
  - id: COM52.uso
    pregunta: "¿Cómo se usa paso a paso y cómo se interpreta la salida?"
    obligatorio: true
    evidencias: [manual de usuario, material de formación]
  - id: COM52.advertencias
    cubre: [ISO14971-8]
    pregunta: "¿Qué advertencias, precauciones y riesgos residuales deben conocer los usuarios (de COM-13 y COM-14)?"
    obligatorio: true
    evidencias: [COM-13, COM-14]
  - id: COM52.rendimiento
    pregunta: "¿Qué datos de rendimiento y limitaciones se comunican al usuario (de COM-31 y COM-41)?"
    obligatorio: true
    evidencias: [COM-31, COM-41]
  - id: COM52.requisitos_minimos
    pregunta: "¿Qué requisitos mínimos de hardware, navegador, red y seguridad necesita (RGSF 17.4)?"
    obligatorio: true
    evidencias: [COM-22]
  - id: COM52.incidentes
    cubre: [ISO13485-7.2.3]
    pregunta: "¿Cómo debe notificar el usuario un problema o incidente?"
    obligatorio: true
    evidencias: [PR-10]
---

# Instrucciones de uso

**Producto:** {{producto.nombre}} · **Versión:** {{producto.version}} · **Fabricante y usuario:** {{hospital.nombre}} ({{comunicacion.servicio}})

Producto sanitario fabricado y utilizado exclusivamente en {{hospital.nombre}} (art. 5.5 del Reglamento (UE) 2017/745). Clase {{producto.clase}}.

## 1. Identificación en la aplicación

[[PENDIENTE COM52.identificacion]]

## 2. Finalidad prevista

{{producto.finalidad_prevista}}

- Indicaciones: {{producto.indicaciones}}
- Contraindicaciones o limitaciones: {{producto.contraindicaciones}}
- Pacientes: {{producto.grupo_pacientes}} · Usuarios: {{producto.usuarios_previstos}}

## 3. Uso e interpretación de la salida

[[PENDIENTE COM52.uso]]

## 4. Advertencias y precauciones

[[PENDIENTE COM52.advertencias]]

## 5. Rendimiento y limitaciones

[[PENDIENTE COM52.rendimiento]]

## 6. Requisitos mínimos

[[PENDIENTE COM52.requisitos_minimos]]

## 7. Notificación de problemas e incidentes

[[PENDIENTE COM52.incidentes]]

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
