---
id: COM-10
titulo: Finalidad prevista, calificación y clasificación
capa: comunicacion
prioridad: 2
se_presenta_aemps: false
requisitos: [RD-9.3, AEMPS-5.3, MDR-5.5-f, MDR-5.5-a, RD-9.6-7, ISO14971-5.2]
campos:
  - id: COM10.calificacion
    pregunta: "¿Por qué es producto sanitario? (Finalidad médica sobre pacientes individuales y acción sobre los datos más allá de almacenar, comunicar o buscar; MDCG 2019-11.) Si ya existe un informe previo de calificación, súbelo."
    obligatorio: true
    evidencias: [informe de calificación previo]
  - id: COM10.clasificacion
    pregunta: "¿Por qué es de clase I o IIa? Indica la regla, la gravedad de la situación clínica y el peso de la información (informa, dirige, trata o diagnostica)."
    obligatorio: true
    evidencias: [informe de clasificación previo]
  - id: COM10.uso_indebido_previsible
    cubre: [ISO14971-5.2]
    pregunta: "¿Qué usos indebidos son previsibles que podrían elevar la clase (p. ej. usarlo para desescalar vigilancia o para decidir sin juicio clínico)? ¿Cómo se previenen?"
    obligatorio: true
    evidencias: []
  - id: COM10.ambito
    pregunta: "Confirma que el producto solo se usará dentro de la entidad jurídica (incluido el acceso remoto) y que no se cederá ni venderá."
    obligatorio: true
    evidencias: []
---

# Finalidad prevista, calificación y clasificación

**Producto:** {{producto.nombre}} v{{producto.version}}

## 1. Finalidad prevista

{{producto.finalidad_prevista}}

| Elemento | Valor |
|---|---|
| Indicaciones | {{producto.indicaciones}} |
| Contraindicaciones o limitaciones | {{producto.contraindicaciones}} |
| Grupo de pacientes | {{producto.grupo_pacientes}} |
| Usuarios | {{producto.usuarios_previstos}} |
| Entorno | {{producto.entorno_uso}} |

## 2. Calificación como producto sanitario

[[PENDIENTE COM10.calificacion]]

## 3. Clasificación

Clase **{{producto.clase}}** · {{producto.regla_clasificacion}} · {{producto.justificacion_clase}}

[[PENDIENTE COM10.clasificacion]]

Referencia: MDCG 2019-11, anexo III (matriz IMDRF). Información que **informa** el manejo: IIa en cualquier situación; que **dirige** el manejo: IIa en situación grave o no grave, IIb en crítica; que **trata o diagnostica**: IIa solo en situación no grave. La vigilancia continua de constantes vitales en anestesia, UCI o urgencias es IIb (regla 11b); la regla 22 (lazo cerrado) es siempre III.

## 4. Uso indebido razonablemente previsible

[[PENDIENTE COM10.uso_indebido_previsible]]

## 5. Ámbito de uso

[[PENDIENTE COM10.ambito]]

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
