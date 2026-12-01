---
id: PR-02
titulo: Estrategia de cumplimiento normativo y gestión de cambios
capa: institucional
prioridad: 2
se_presenta_aemps: false
requisitos: [SGC-a, RD-9.3, RD-9.4, RD-9.6-7, RD-9.8, RD-9.10, AEMPS-12-B, AEMPS-12-CE, MDR-5.5-a, ISO13485-7.3]
campos:
  - id: PR02.puerta_entrada
    pregunta: "¿Quién y cómo confirma, antes de iniciar una comunicación, que el producto es sanitario, de clase I o IIa y elegible para in-house? ¿Queda registrado?"
    obligatorio: true
    evidencias: [informe de calificación y clasificación previo]
  - id: PR02.vigilancia_normativa
    pregunta: "¿Cómo se siguen los cambios normativos (MDR, RD, guías MDCG, AEMPS, AI Act) y quién los evalúa?"
    obligatorio: true
    evidencias: []
  - id: PR02.cambio_significativo
    pregunta: "¿Qué criterios definen un cambio significativo (que obliga a revalidar o a actualizar la comunicación a la AEMPS)? Hay una propuesta por defecto; ajústala."
    obligatorio: true
    evidencias: []
  - id: PR02.aprobacion_cambios
    pregunta: "¿Quién aprueba un cambio y su puesta en producción?"
    obligatorio: true
    evidencias: []
---

# PR-02 · Estrategia de cumplimiento normativo y gestión de cambios

## 1. Puerta de entrada de un producto

[[PENDIENTE PR02.puerta_entrada]]

Condiciones que deben cumplirse y documentarse antes de abrir una comunicación (COM-10):

1. Es producto sanitario (finalidad médica sobre pacientes individuales; MDCG 2019-11).
2. Clase I o IIa, no implantable (RD 9.3).
3. Uso exclusivo en {{hospital.entidad_juridica}} (MDR 5.5.a; RD 9.6-9.7).
4. Todo el diseño, desarrollo y validación se hace dentro de la entidad jurídica (RD 9.4).
5. Sin equivalente con marcado CE que cubra la necesidad (MDR 5.5.c, COM-02).

## 2. Seguimiento normativo

[[PENDIENTE PR02.vigilancia_normativa]]

## 3. Gestión de cambios

### 3.1 Cambio significativo

[[PENDIENTE PR02.cambio_significativo]]

Propuesta por defecto. Se considera significativo, y requiere revalidación y evaluar si hay que actualizar la comunicación a la AEMPS:

- un cambio de la finalidad prevista, la población, los usuarios, el entorno de uso o las indicaciones;
- un cambio que pueda alterar la clase;
- un reentrenamiento del modelo con datos nuevos, o un cambio de arquitectura, de variables de entrada o de umbral de decisión;
- un cambio de plataforma o integración que afecte a los datos de entrada o a la presentación de resultados;
- una corrección de un defecto con impacto en la seguridad.

No significativos: cambios estéticos sin efecto en la información clínica, o parches de seguridad sin cambio funcional verificados por regresión.

### 3.2 Aprobación

[[PENDIENTE PR02.aprobacion_cambios]]

Cada cambio se registra en REG-04 y en el COM-61 del producto. Las modificaciones se comunican en la aplicación de la AEMPS, que decide si requieren una nueva comunicación (con tasa). El cese de un producto también se comunica.

## Fuentes

| Dato | Fuente | Fecha |
|---|---|---|
| | | |
