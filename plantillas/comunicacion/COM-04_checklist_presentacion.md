---
id: COM-04
titulo: Lista de comprobación para presentar la comunicación a la AEMPS
capa: comunicacion
prioridad: 1
se_presenta_aemps: false
requisitos: [AEMPS-12-B, AEMPS-TASA, RD-9.8, RD-9.3, RD-9.4]
campos:
  - id: COM04.tasa
    pregunta: "¿Se ha pagado la tasa? ¿Fecha de pago y dónde está el justificante? (Hay que presentar en el mes siguiente.)"
    obligatorio: true
    evidencias: [justificante de pago]
  - id: COM04.alta_hospital
    pregunta: "¿El hospital está dado de alta en la aplicación, con la declaración pública actualizada para incluir este producto?"
    obligatorio: true
    evidencias: [captura de la aplicación]
---

# Lista de comprobación para presentar la comunicación

**Producto:** {{producto.nombre}} v{{producto.version}} · **Servicio:** {{comunicacion.servicio}}

## Condiciones de alcance

- [ ] Clase {{producto.clase}} (solo I o IIa) y no implantable (RD 9.3).
- [ ] Sin subcontratación de ninguna fase: `comunicacion.subcontratacion` = {{comunicacion.subcontratacion}} (RD 9.4).
- [ ] Uso exclusivo en la entidad: `comunicacion.uso_exclusivo_entidad` = {{comunicacion.uso_exclusivo_entidad}} (MDR 5.5.a).

## Requisitos previos institucionales

- [ ] Persona responsable designada (INS-02): {{responsable.nombre}}.
- [ ] Alta del hospital en la aplicación y declaración pública (INS-04) actualizada con este producto.

[[PENDIENTE COM04.alta_hospital]]

## Tasa

[[PENDIENTE COM04.tasa]]

- Fecha de pago: {{comunicacion.fecha_pago_tasa}}. Presentar como muy tarde un mes después.
- Comprobar el importe vigente en la relación de tasas de la AEMPS.

## Datos de la comunicación en la aplicación

- [ ] Datos de la instalación: {{hospital.nombre}}, {{hospital.direccion}}.
- [ ] Servicio: {{comunicacion.servicio}}.
- [ ] Producto: {{producto.nombre}}, {{producto.tipo}}, clase {{producto.clase}}.
- [ ] Usuario que presenta: {{comunicacion.usuario_aplicacion}}.

## Documentos que se adjuntan

- [ ] COM-02 Justificación de no alternativa (incluye la estimación de unidades).
- [ ] COM-01 Descripción general del producto y su uso.
- [ ] COM-03 Declaración de disponibilidad (anexo II), firmada.
- [ ] Justificante de pago de la tasa.

## Tras presentar

- [ ] Anotar en la ficha la fecha de presentación y el número de comunicación; poner el estado en "presentada".
- [ ] Archivar el correo de confirmación (PR-01).
