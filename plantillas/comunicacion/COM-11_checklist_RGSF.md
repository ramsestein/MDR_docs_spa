---
id: COM-11
titulo: Lista de comprobación de requisitos generales de seguridad y funcionamiento (anexo III AEMPS)
capa: comunicacion
prioridad: 2
se_presenta_aemps: false
requisitos: [MDR-5.5, MDR-ANEXO-I, AEMPS-ANEXO-III, SGC-b, AEMPS-5.3]
campos:
  - id: COM11.generales
    pregunta: "RGSF 1-9 (seguridad y rendimiento, gestión de riesgos, ergonomía y uso, vida útil, beneficio-riesgo): ¿cómo se demuestra cada uno y en qué documento?"
    obligatorio: true
    evidencias: [COM-13, COM-14, COM-41, COM-50]
  - id: COM11.entorno
    pregunta: "RGSF 14 (interacción con el entorno), en especial 14.2.d (interacción negativa del software con el entorno informático): ¿cómo se cumple?"
    obligatorio: true
    evidencias: [COM-22, COM-23, COM-51]
  - id: COM11.medicion
    pregunta: "RGSF 15 (función de diagnóstico o medición): ¿el producto calcula o muestra valores con unidades (medición)? Si es así, exactitud y unidades; si no, justifica que no aplica."
    obligatorio: true
    evidencias: []
  - id: COM11.software
    pregunta: "RGSF 17 (sistemas electrónicos programables): repetibilidad y fiabilidad (17.1), ciclo de vida, riesgos, seguridad de la información, verificación y validación (17.2), plataformas móviles (17.3), requisitos mínimos de hardware, red y seguridad (17.4)."
    obligatorio: true
    evidencias: [COM-20 a COM-24, COM-51, COM-52]
  - id: COM11.activos
    pregunta: "RGSF 18 (productos activos; el software es un producto activo): ¿qué apartados aplican (p. ej. 18.8, protección frente a accesos no autorizados) y cómo se cumplen?"
    obligatorio: true
    evidencias: [COM-51]
  - id: COM11.informacion
    pregunta: "RGSF 23 (etiqueta e instrucciones de uso, que pueden ser electrónicas): ¿cómo se cumple?"
    obligatorio: true
    evidencias: [COM-52]
  - id: COM11.no_aplicables
    pregunta: "Confirma que no aplican los RGSF 10-13, 16 y 19-21 (propiedades químicas y biológicas, contaminación, medicamentos, materiales biológicos, radiación, implantables activos, riesgos mecánicos y térmicos, suministro de energía o sustancias) y el 22 (uso por profanos), o indica cuál sí."
    obligatorio: true
    evidencias: []
  - id: COM11.resumen
    pregunta: "¿Se cumplen plenamente todos los RGSF aplicables? Si no, cuál y por qué (esto pasa a la declaración pública)."
    obligatorio: true
    evidencias: []
---

# Lista de comprobación de los RGSF

**Producto:** {{producto.nombre}} v{{producto.version}} · Estructura del anexo III de la instrucción AEMPS.

| RGSF (anexo I MDR) | Aplicable Sí/No | Justificación y métodos de demostración del cumplimiento | Identidad y localización de los documentos |
|---|---|---|---|
| **I. Requisitos generales (1-9)** | Sí | [[PENDIENTE COM11.generales]] | COM-13, COM-14, COM-41, COM-50 |
| **II. 10. Propiedades químicas, físicas y biológicas** | No | Ver apartado de no aplicables | — |
| **11. Infección y contaminación microbiana** | No | Ver apartado de no aplicables | — |
| **12. Productos con sustancia medicinal** | No | Ver apartado de no aplicables | — |
| **13. Materiales de origen biológico** | No | Ver apartado de no aplicables | — |
| **14. Fabricación e interacción con el entorno** (en especial 14.2.d) | Sí (parcial) | [[PENDIENTE COM11.entorno]] | COM-22, COM-23, COM-51 |
| **15. Función de diagnóstico o medición** | Por determinar | [[PENDIENTE COM11.medicion]] | COM-23, COM-41 |
| **16. Protección contra las radiaciones** | No | Ver apartado de no aplicables | — |
| **17. Sistemas electrónicos programables** (17.1-17.4) | Sí | [[PENDIENTE COM11.software]] | COM-20 a COM-24, COM-51, COM-52 |
| **18. Productos activos** | Sí (parcial) | [[PENDIENTE COM11.activos]] | COM-51 |
| **19. Implantables activos** | No | Ver apartado de no aplicables | — |
| **20. Riesgos mecánicos y térmicos** | No | Ver apartado de no aplicables | — |
| **21. Suministro de energía o sustancias** | No | Ver apartado de no aplicables | — |
| **22. Uso por profanos** | No | Ver apartado de no aplicables | — |
| **III. 23. Etiqueta e instrucciones de uso** (23.1, 23.2, 23.4) | Sí | [[PENDIENTE COM11.informacion]] | COM-52 |

## RGSF no aplicables

[[PENDIENTE COM11.no_aplicables]]

## Normas y especificaciones aplicadas

Las declaradas por el hospital en INS-05 ({{calidad.normas_referencia}}), más las específicas del producto que se indiquen en COM-20 y COM-51. En cada fila, indica si la norma usada está armonizada (presunción de conformidad) o se aplica como estado de la técnica (ver normativa/normas.yaml).

## Conclusión

[[PENDIENTE COM11.resumen]]

Valor en la ficha: RGSF cumplidos plenamente = {{producto.rgsf_cumplidos_plenamente}}; no cumplidos = {{producto.rgsf_no_cumplidos}}.

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
