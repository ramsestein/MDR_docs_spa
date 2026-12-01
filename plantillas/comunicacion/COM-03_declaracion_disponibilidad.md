---
id: COM-03
titulo: Declaración de la disponibilidad de documentación sobre el producto in house (anexo II AEMPS)
capa: comunicacion
prioridad: 1
se_presenta_aemps: true
requisitos: [AEMPS-ANEXO-II, RD-9.8, MDR-5.5-f, AEMPS-5.1, AEMPS-5.2, AEMPS-5.3, AEMPS-5.4]
campos:
  - id: COM03.verificacion
    pregunta: "Antes de firmar: ¿están completos (sin PENDIENTE ni REVISAR) todos los documentos de prioridad 2 de esta comunicación y los procedimientos institucionales? (Comprobar con `mdr.py estado`.)"
    obligatorio: true
    evidencias: [salida de mdr.py estado]
---

# Declaración de la disponibilidad de documentación sobre el producto *in house*

**Nombre del hospital:** {{hospital.nombre}}

**Dirección:** {{hospital.direccion}}

**Identificación del producto *in house*:** {{producto.nombre}}, versión {{producto.version}} ({{producto.identificador}}). {{producto.descripcion_breve}}

**Servicio del hospital:** {{comunicacion.servicio}}

El hospital {{hospital.nombre}} declara que dispone de la documentación descrita en el apartado 10, puntos 5.1 a 5.4, de la instrucción sobre el procedimiento de comunicación de inicio de la actividad de fabricación de productos sanitarios por hospitales para su uso exclusivo, correspondiente al tipo de producto fabricado, que se utiliza exclusivamente en {{hospital.nombre}}, y se compromete a ponerla a disposición de la AEMPS en un plazo máximo de 15 días tras su requerimiento.

Fecha y lugar: ______________________

Nombre, función y firma de la persona responsable de la actividad de fabricación *in house* en el hospital: {{responsable.nombre}}, {{responsable.cargo}}

______________________

---

### Comprobación interna previa a la firma (no se presenta)

[[PENDIENTE COM03.verificacion]]

| Apartado de la instrucción | Dónde está en este expediente |
|---|---|
| 5.1 Instalación (para software: infraestructura y entornos) | PR-04 apdo. 3; PR-14; COM-22; COM-51; COM-53 |
| 5.2 Proceso de fabricación (SGC, riesgos, diseño y validación del software, trazabilidad, proveedores, archivo) | INS-01, INS-05, PR-01 a PR-14; COM-12 a COM-14; COM-20 a COM-25 |
| 5.3 Diseño y rendimiento (descripción, finalidad, RGSF y normas, datos preclínicos y clínicos, ciberseguridad, etiquetado e IFU) | COM-01, COM-10, COM-11, COM-30 a COM-32, COM-40 a COM-42, COM-50, COM-51, COM-52 |
| 5.4 Seguimiento de la experiencia clínica | PR-06, PR-08, PR-10; COM-25; COM-60; REG-01, REG-03, REG-07 |
