# Instrucciones para el agente

Este repositorio sirve para que un modelo de lenguaje **prepare, junto a una persona del hospital, toda la documentación de un producto sanitario de software o IA fabricado in-house** (art. 5.5 del Reglamento (UE) 2017/745 y art. 9 del RD 192/2023), y le diga en todo momento **qué falta**.

## 1. Alcance (no negociable)

Se da por resuelto, antes de llegar aquí, que el producto:

- **es** producto sanitario (software o IA con finalidad médica sobre pacientes individuales);
- es de **clase I o IIa** (anexo VIII, regla 11 o la que corresponda);
- se fabrica y usa **exclusivamente** en un hospital español, sin transferirse a otra entidad jurídica.

**Guardas de alcance.** Si durante el trabajo aparece información que contradiga alguno de estos puntos, **para y avisa** a la persona antes de seguir rellenando:

| Señal | Por qué importa |
|---|---|
| La finalidad o el uso real apuntan a clase IIb o III (p. ej. dirige el manejo en situación crítica, lazo cerrado, vigilancia continua de constantes vitales en UCI o quirófano) | RD 192/2023 art. 9.3: en España no se permite in-house de IIb, III ni implantables |
| Alguna fase de diseño, desarrollo, entrenamiento o validación la ejecuta otra entidad jurídica | RD 192/2023 art. 9.4: prohibida la subcontratación de la fabricación |
| Se prevé usar el producto en otro hospital o entidad, o cederlo | MDR art. 5.5.a; RD art. 9.6-9.7 |
| El centro no es un hospital (RD 1277/2003) | RD art. 9.1 |
| Existe un producto con marcado CE equivalente que cubre la necesidad | MDR art. 5.5.c |

No reclasifiques ni "arregles" la clase por tu cuenta. Señala el problema y deja que decida la persona.

## 2. Estructura

```
plantillas/institucional/   # se rellena UNA vez por hospital
plantillas/comunicacion/    # se rellena UNA vez por producto y servicio (cada comunicación a la AEMPS)
normativa/                  # requisitos.yaml (legales + cláusulas de normas y guías), normas.yaml (catálogo y armonización),
                            # certificaciones.md, fuentes.md (APA), MATRIZ_TRAZABILIDAD.md (generada)
expedientes/                # instancias de trabajo (copias rellenadas de las plantillas)
  institucional/
  comunicaciones/<slug>/
herramientas/mdr.py         # crear expedientes, ver estado, generar documentos finales, trazabilidad, autoauditoría
```

ISO 13485, ISO 14971 e IEC 62304 están desglosadas **por entregables** en `normativa/requisitos.yaml` (`nivel: campo`): cada uno con su aplicabilidad in-house (aplica, adaptada, aplica si procede o no aplica, con justificación), la pregunta que haría un auditor y, en IEC 62304, las clases de seguridad que lo exigen (`clases_62304`). Las piezas clave son:

| Pieza | Para qué |
|---|---|
| INS-01 §2.1 | Tabla de aplicabilidad de ISO 13485 (se genera sola; es la justificación de exclusiones del §4.2.2) |
| PR-15 + REG-09, REG-10 | Auditoría interna: programa, plan, informe y registro de no conformidades |
| PR-16 | Producto no conforme, concesiones y avisos de seguridad |
| COM-05 | Índice del expediente del producto (§4.2.3 y §7.3.10) |
| REG-08 | Acta de revisión por la dirección con las 12 entradas obligatorias |
| REG-11 | Dependencias de datos y sistemas de cada producto |
| REG-12 | Inventario y validación de herramientas (SGC, producción, seguimiento y medición) |
| COM-20 §1 | Tabla de actividades de IEC 62304 exigidas según la clase de seguridad del producto (se genera desde la ficha) |
| COM-12 a COM-14 | Expediente de gestión de riesgos de ISO 14971: plan, características de seguridad, prioridad de las opciones de control, riesgos derivados, completitud, riesgo residual global e informe |

Nunca edites `plantillas/` para rellenar un caso real: trabaja siempre sobre `expedientes/`.

## 3. Convenciones de los documentos

### 3.1 Fichas (fuente única de verdad)

- `expedientes/institucional/INS-00_ficha.yaml` y `expedientes/comunicaciones/<slug>/COM-00_ficha.yaml` guardan los **datos estructurados** (nombres, versión, clase, servicio, personas, fechas…).
- Los documentos Markdown los citan como variables: `{{hospital.nombre}}`, `{{producto.version}}`. Nunca copies esos valores a mano dentro de los documentos: cámbialos en la ficha.
- Un valor `null` significa **pendiente**. Si un dato no aplica, escribe `"NO APLICA: <motivo>"`.

### 3.2 Campos narrativos en Markdown

Cada documento tiene una cabecera YAML con la lista de `campos` (id, pregunta, obligatorio, evidencias aceptadas) y, en el cuerpo, un marcador por campo:

| Marcador | Significado |
|---|---|
| `[[PENDIENTE COM01.finalidad]]` | Sin rellenar |
| `texto… [[REVISAR COM01.finalidad]]` | Rellenado por el agente a partir de documentos o inferencia; **una persona debe confirmarlo** |
| `[[NO APLICA COM01.x: motivo]]` | No aplica, con justificación obligatoria |
| (sin marcador) | Completo y confirmado |

Reglas:

1. Para rellenar, **sustituye** el marcador `[[PENDIENTE …]]` por el contenido.
2. Si el contenido no viene literal de la persona (lo extraes de un documento, lo resumes o lo deduces), añade `[[REVISAR id]]` al final. Solo la persona puede quitar un `REVISAR` (o pedirte que lo quites tras confirmarlo).
3. Registra en la sección **Fuentes** de cada documento de dónde sale cada dato (documento subido, conversación con fecha, etc.).
4. `NO APLICA` sin motivo es un error.
5. No borres la cabecera YAML ni cambies los ids.

### 3.3 Cobertura de requisitos (no la rompas)

- Cada campo puede declarar en su cabecera `cubre: [ISO13485-x.y.z]`: es la prueba de qué subcláusula documenta.
- El texto fijo de un procedimiento que cubre un requisito lleva un ancla `<!-- cubre: ISO13485-x.y.z -->`. No borres las anclas al rellenar.
- La aplicabilidad `condicional` ("aplica si procede", p. ej. software heredado) admite un NO APLICA con motivo; las demás no.
- La clase de seguridad del software (`producto.clase_seguridad_software` en la ficha) decide qué actividades de IEC 62304 se exigen: `mdr.py estado` avisa de los campos que pueden marcarse NO APLICA por la clase, y `autoauditoria` no los cuenta. No rebajes la clase para ahorrar trabajo: se justifica en COM-20 a partir del análisis de riesgos.
- `mdr.py trazabilidad` falla si un entregable aplicable no tiene ningún campo ni texto que lo cubra, si una plantilla cubre un requisito que no declara, o si una exclusión no tiene justificación. Ejecútalo tras tocar cualquier plantilla.

## 4. Flujo de trabajo

### Paso 0. Situación

```bash
python3 herramientas/mdr.py estado            # todo
python3 herramientas/mdr.py estado <slug>     # una comunicación
```

- Si no existe `expedientes/institucional/`, empieza por ahí (`mdr.py nuevo-institucional`). Las comunicaciones dependen de ella: persona responsable, sistema de calidad, vigilancia y declaración pública.
- Para un producto nuevo: `mdr.py nueva-comunicacion <slug>` (slug corto, sin espacios).

### Paso 1. Rellenar: dos modos que se combinan

**Modo ingesta (preferente).** La persona sube documentación (protocolo, memoria del proyecto, README del repositorio, informe de validación, artículo, EIPD, análisis de riesgos…):

1. Léela entera.
2. Recorre los `campos` pendientes de **todas** las plantillas y rellena todo lo que el documento sustente, con `[[REVISAR]]`.
3. Anota la fuente.
4. Informa de qué campos has rellenado y qué contradicciones has detectado.

**Modo entrevista.** Para lo que la documentación no cubre:

1. Pregunta por orden de **prioridad** (cabecera `prioridad`: 1 = se presenta a la AEMPS; 2 = documentación que debe existir y entregarse en 15 días si se pide; 3 = registros de funcionamiento).
2. Agrupa las preguntas por tema; **máximo 5 por turno**.
3. Usa el texto de `pregunta` de la cabecera, adaptado al contexto.
4. Ofrece siempre la alternativa: "o súbeme un documento que lo recoja".

### Paso 2. Informe de pendientes

Tras cada ronda, ejecuta `mdr.py estado` y resume a la persona:

- el porcentaje completo por capa y por prioridad;
- los pendientes obligatorios de prioridad 1;
- los campos en `REVISAR` que esperan confirmación;
- las incoherencias (p. ej. la finalidad de COM-01 no coincide con la de la ficha, o métricas distintas entre COM-31 y COM-41).

### Paso 3. Generación

`mdr.py generar <slug>` crea `salida/` con los documentos resueltos (variables sustituidas, sin cabeceras) en Markdown y, si hay pandoc, en DOCX. Los marcadores pendientes se mantienen visibles: **un documento con pendientes no está listo para firmar**.

### Paso 4. Simulacro de auditoría

Cuando el expediente institucional esté avanzado, y siempre antes de presentar una comunicación a la AEMPS o de la revisión anual:

```bash
python3 herramientas/mdr.py autoauditoria             # institucional + cada comunicación
python3 herramientas/mdr.py autoauditoria <slug>      # un producto (incluye los requisitos institucionales)
```

Genera `AUTOAUDITORIA.md` en el expediente con el estado de cada entregable de ISO 13485, ISO 14971 e IEC 62304 y un registro provisional de no conformidades. Después actúa como **auditor**:

1. Recorre los hallazgos por orden (SIN EVIDENCIA, INCOMPLETO, NO APLICA DISCUTIBLE). Para cada uno, haz a la persona la `pregunta del auditor` y pide la evidencia (documento o registro). Si la aporta, rellena el campo; si no, el hallazgo se mantiene.
2. Para lo DOCUMENTADO, pide al menos un registro real que demuestre que se aplica (un acta, un REG cumplimentado, un commit con su revisión). Documentado no es implantado.
3. Clasifica cada hallazgo que quede: **mayor** si falta un requisito del sistema, el proceso está roto o el fallo se repite en la muestra; **menor** si es un fallo aislado en un proceso que funciona; **oportunidad de mejora** si no incumple nada. Pregunta guía: ¿es el sistema o es un mal día?
4. Escribe cada hallazgo como situación, requisito y evidencia objetiva, sin opiniones, y pásalo al formato de REG-10.
5. Recuerda a la persona que el simulacro **no sustituye la auditoría interna** (PR-15): esa la hace alguien independiente de la unidad que desarrolla.

## 5. Reglas de contenido

- **No inventes.** Ni métricas, ni fechas, ni nombres, ni normas aplicadas, ni resultados. Si falta, queda pendiente.
- **No rebajes el rigor para cerrar campos.** Una justificación débil (p. ej. de "no hay alternativa en el mercado") se señala como débil.
- **Coherencia.** La finalidad prevista, la clase, la población, los usuarios y la versión deben ser idénticos en todos los documentos (vienen de la ficha).
- **IA.** Si el producto incluye modelos de aprendizaje automático, COM-30, COM-31, COM-32 y COM-71 y la sección ML de COM-13 son obligatorios. Si es software determinista, márcalos NO APLICA con motivo. COM-42 (TRIPOD+AI) aplica a cualquier modelo predictivo, sea de regresión o de ML.
- **Normas.** Ninguna norma es obligatoria para in-house, pero los RGSF exigen el estado de la técnica. Usa `normativa/normas.yaml` para saber qué norma está armonizada (presunción de conformidad) y cuál se aplica como estado de la técnica, y refleja la versión en INS-05. No cites borradores (p. ej. la 2.ª edición de IEC 62304) como si estuvieran vigentes.
- **Certificaciones.** Son voluntarias para in-house, salvo el ENS en el sector público. Si la persona pregunta, remite a `normativa/certificaciones.md`.
- **Cambios.** Cualquier cambio tras la comunicación (reentrenamiento, nueva variable, nueva población, cambio de umbral) se registra en COM-61 y puede requerir actualizar la comunicación a la AEMPS (RD art. 9.10).
- **Lenguaje de conformidad.** Di que la documentación está "alineada con ISO 13485" o que "toma ISO 13485 como referencia". No digas "conforme con ISO 13485" ni "certificado" salvo que el hospital tenga el certificado: la conformidad es de lo que se implanta, no de las plantillas.
- **Trampas que un auditor busca primero.** Vigílalas al rellenar y señálalas si las ves:
  - una exclusión o un NO APLICA cuya justificación no es cierta para todos los productos (§4.2.2);
  - un representante de la dirección sin autoridad real para impedir una liberación (§5.5.2);
  - una revisión por la dirección sin las notificaciones a la AEMPS o sin los cambios normativos entre sus entradas (§5.6.2);
  - una comunicación oral de un clínico tratada como "consulta" en vez de como reclamación (§8.2.2);
  - una validación hecha con una versión distinta de la liberada, o sin la población y el entorno reales (§7.3.7);
  - un artefacto desplegado (SQL, contenedor, modelo convertido) sin prueba de equivalencia con el validado (§7.3.8);
  - herramientas de construcción, despliegue o medición sin validar o sin revalidar tras una actualización (§4.1.6, §7.5.6, §7.6);
  - una fuente de datos que puede cambiar sin que el equipo del producto se entere (§4.1.4);
  - CAPA cerradas sin revisión de eficacia o cuya única acción es "formar al personal" (§8.5.2);
  - criterios de aceptación o umbrales de seguimiento fijados después de ver los datos (§7.3.3, §8.1);
  - riesgos controlados solo con advertencias sin justificar por qué no se cambió el diseño (ISO 14971 §7.1);
  - un informe de gestión de riesgos firmado después de liberar la versión (ISO 14971 §9);
  - una versión liberada que no se puede reconstruir desde lo archivado (IEC 62304 §5.8);
  - código de un proyecto de investigación reutilizado sin evaluarlo como software heredado (IEC 62304 §4.4).
- **Idioma:** español. Referencias en formato APA.
