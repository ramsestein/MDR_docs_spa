# Matriz de trazabilidad requisito → documento

Generada con `python3 herramientas/mdr.py trazabilidad`. No editar a mano.

Los requisitos de ISO 13485, ISO 14971 e IEC 62304 se comprueban a nivel de campo: cada entregable debe estar cubierto por un campo concreto (`cubre` en la cabecera) o por texto fijo del procedimiento (ancla `<!-- cubre: … -->`).

## ISO 13485 por entregables

| Requisito | Fuente | Resumen | Aplicabilidad in-house | Cubierto por (documento y campo) |
|---|---|---|---|---|
| ISO13485-4.1.1 | ISO 13485 §4.1.1 | Documentar el SGC y mantener su eficacia; documentar el papel o papeles que asume la organización según los requisitos regulatorios | Aplica | INS-01 (INS01.roles) |
| ISO13485-4.1.2 | ISO 13485 §4.1.2 | Determinar los procesos del SGC y aplicar un enfoque basado en riesgo a su control | Aplica | INS-01 (INS01.procesos) |
| ISO13485-4.1.3 | ISO 13485 §4.1.3 | Secuencia e interacción de procesos; criterios, métodos, recursos, seguimiento y registros de cada proceso | Aplica | INS-01 (INS01.procesos, texto) |
| ISO13485-4.1.4 | ISO 13485 §4.1.4 | Gestionar los cambios en los procesos: evaluar su impacto en el SGC y en los productos antes de implantarlos | Aplica | COM-53 (COM53.cambios_entorno); PR-02 (PR02.cambios_entorno); REG-11 (texto) |
| ISO13485-4.1.5 | ISO 13485 §4.1.5 | Procesos externalizados: la responsabilidad no se externaliza; control proporcional al riesgo y acuerdos de calidad por escrito | Aplica adaptada | PR-04 (PR04.acuerdos_proveedores, PR04.frontera_subcontratacion, PR04.interfaces_internas) |
| ISO13485-4.1.6 | ISO 13485 §4.1.6 | Validar el software usado en el SGC antes de su uso y tras cambios, de forma proporcional al riesgo | Aplica | PR-04 (PR04.validacion_herramientas); REG-12 (texto) |
| ISO13485-4.2.1 | ISO 13485 §4.2.1 | Documentación del SGC: política y objetivos, manual, procedimientos y registros exigidos, y la que exija la normativa | Aplica | INS-01 (texto); PR-01 (PR01.repositorio) |
| ISO13485-4.2.2 | ISO 13485 §4.2.2 | Manual de calidad: alcance, justificación de exclusiones y no aplicaciones, procedimientos, interacción de procesos y estructura documental | Aplica | INS-01 (INS01.exclusiones, texto) |
| ISO13485-4.2.3 | ISO 13485 §4.2.3 | Expediente de cada producto: descripción, finalidad, etiquetado e instrucciones, especificaciones, fabricación, seguimiento y medición, instalación y servicio | Aplica | COM-05 (COM05.ubicacion, texto) |
| ISO13485-4.2.4 | ISO 13485 §4.2.4 | Control de documentos: aprobación, revisión, estado de revisión, disponibilidad, documentos externos, obsoletos (se conserva una copia durante la vida útil) | Aplica | PR-01 (PR01.aprobacion, PR01.obsoletos) |
| ISO13485-4.2.5 | ISO 13485 §4.2.5 | Control de registros: identificación, integridad, recuperación, conservación (vida útil y al menos 2 años desde la liberación) y protección de datos de salud | Aplica | PR-01 (PR01.conservacion, PR01.repositorio) |
| ISO13485-5.1-5.2 | ISO 13485 §5.1-5.2 | Compromiso de la dirección (con evidencias) y enfoque al cliente: requisitos del usuario y regulatorios determinados y cumplidos | Aplica | INS-01 (INS01.politica); PR-03 (texto) |
| ISO13485-5.3 | ISO 13485 §5.3 | Política de calidad: compromiso de cumplir requisitos y de mantener la eficacia del SGC, marco para objetivos, comunicada y revisada | Aplica | INS-01 (INS01.politica) |
| ISO13485-5.4 | ISO 13485 §5.4 | Objetivos de calidad medibles, incluidos los necesarios para cumplir requisitos regulatorios y de producto; planificación y mantenimiento de la integridad del SGC en los cambios | Aplica | PR-03 (PR03.objetivos) |
| ISO13485-5.5.1 | ISO 13485 §5.5.1 | Responsabilidades y autoridades documentadas; independencia y autoridad de quien verifica y libera | Aplica | COM-24 (COM24.autorizacion); INS-01 (INS01.organizacion); PR-07 (PR07.liberacion) |
| ISO13485-5.5.2 | ISO 13485 §5.5.2 | Representante de la dirección con responsabilidad y autoridad sobre el SGC, que informa a la dirección y promueve la conciencia de los requisitos regulatorios | Aplica | INS-01 (INS01.representante) |
| ISO13485-5.5.3 | ISO 13485 §5.5.3 | Comunicación interna, incluida la de la eficacia del SGC | Aplica | PR-03 (PR03.comunicacion_interna) |
| ISO13485-5.6.1 | ISO 13485 §5.6.1 | Revisión por la dirección a intervalos planificados y documentados, con registros | Aplica | PR-03 (PR03.revision); REG-08 (texto) |
| ISO13485-5.6.2 | ISO 13485 §5.6.2 | Entradas mínimas de la revisión: feedback, reclamaciones, notificaciones a autoridades, auditorías, seguimiento de procesos y producto, CAPA, seguimiento de revisiones previas, cambios, recomendaciones de mejora y requisitos regulatorios nuevos o modificados | Aplica | PR-03 (texto); REG-08 (texto) |
| ISO13485-5.6.3 | ISO 13485 §5.6.3 | Salidas registradas: mejoras para mantener la eficacia, mejora del producto, cambios por nuevos requisitos regulatorios y recursos | Aplica | PR-03 (PR03.decisiones, texto); REG-08 (texto) |
| ISO13485-6.1 | ISO 13485 §6.1 | Determinar y proporcionar los recursos para el SGC y los requisitos regulatorios y del usuario | Aplica | PR-03 (texto); PR-04 (PR04.perfiles) |
| ISO13485-6.2 | ISO 13485 §6.2 | Competencia, formación y concienciación, con evaluación de la eficacia de la formación proporcional al riesgo del trabajo | Aplica | PR-04 (PR04.formacion, PR04.perfiles); REG-05 (texto) |
| ISO13485-6.3 | ISO 13485 §6.3 | Infraestructura (incluidos hardware y software) documentada, que evita confusiones de producto, con requisitos de mantenimiento | Aplica | PR-04 (PR04.infraestructura) |
| ISO13485-6.4.1 | ISO 13485 §6.4.1 | Requisitos del entorno de trabajo cuando puede afectar a la calidad del producto | Aplica adaptada | PR-04 (PR04.infraestructura) |
| ISO13485-6.4.2 | ISO 13485 §6.4.2 | Control de la contaminación del producto, del entorno y del personal; requisitos para productos estériles | No aplica | INS-01 §2.1 (justificado) |
| ISO13485-7.1 | ISO 13485 §7.1 | Planificación de la realización del producto con un proceso documentado de gestión de riesgos (ISO 14971) que cubre todo el ciclo | Aplica | COM-13 (COM13.peligros); PR-05 (PR05.metodos, PR05.politica_aceptabilidad); PR-07 (PR07.modelo_desarrollo) |
| ISO13485-7.2.1 | ISO 13485 §7.2.1 | Determinar los requisitos del usuario, los no declarados pero necesarios, los regulatorios y la formación del usuario necesaria para un uso seguro | Aplica | COM-21 (COM21.requisitos_uso) |
| ISO13485-7.2.2 | ISO 13485 §7.2.2 | Revisar los requisitos antes de comprometerse a suministrar el producto, resolver diferencias y registrar la revisión | Aplica | COM-21 (COM21.revision) |
| ISO13485-7.2.3 | ISO 13485 §7.2.3 | Comunicación con los usuarios (información, consultas, feedback, reclamaciones, avisos) y con las autoridades | Aplica | COM-52 (COM52.incidentes); PR-09 (PR09.flujo_comunicacion, PR09.usuarios); PR-16 (PR16.avisos) |
| ISO13485-7.3.2 | ISO 13485 §7.3.1-7.3.2 | Procedimiento y planificación del diseño: etapas, revisiones, verificación, validación, transferencia, responsabilidades y trazabilidad de salidas a entradas | Aplica | COM-20 (COM20.ciclo); PR-07 (PR07.modelo_desarrollo) |
| ISO13485-7.3.3 | ISO 13485 §7.3.3 | Entradas del diseño (funcionales, de rendimiento, usabilidad, seguridad, regulatorias, salidas de la gestión de riesgos), revisadas y aprobadas | Aplica | COM-21 (COM21.funcionales, COM21.rendimiento, COM21.revision, COM21.riesgos) |
| ISO13485-7.3.4 | ISO 13485 §7.3.4 | Salidas del diseño: cumplen las entradas, contienen o referencian los criterios de aceptación y se aprueban antes de liberarse | Aplica | COM-22 (COM22.arquitectura); COM-23 (COM23.trazabilidad); COM-24 (COM24.identificacion) |
| ISO13485-7.3.5 | ISO 13485 §7.3.5 | Revisiones del diseño en las etapas planificadas, con representantes de las funciones implicadas y registros | Aplica | COM-20 (COM20.revisiones) |
| ISO13485-7.3.6 | ISO 13485 §7.3.6 | Verificación del diseño según plan, con métodos, criterios de aceptación y justificación del tamaño muestral | Aplica | COM-23 (COM23.estrategia, COM23.resultados, COM23.trazabilidad) |
| ISO13485-7.3.7 | ISO 13485 §7.3.7 | Validación del diseño con producto representativo, incluida la evaluación clínica o del rendimiento, completada antes de liberar | Aplica | COM-40 (COM40.diseno, COM40.objetivos, COM40.producto_representativo); COM-41 (COM41.conclusion) |
| ISO13485-7.3.8 | ISO 13485 §7.3.8 | Transferencia del diseño: las salidas se verifican como adecuadas para producción antes de convertirse en especificaciones finales | Aplica | COM-23 (COM23.equivalencia) |
| ISO13485-7.3.9 | ISO 13485 §7.3.9 | Control de cambios del diseño: evaluar su efecto en funciones, seguridad, requisitos regulatorios, gestión de riesgos y productos en uso; verificar, validar y aprobar antes de implantar | Aplica | COM-25 (COM25.modificaciones); COM-61 (COM61.historial); PR-02 (PR02.aprobacion_cambios, PR02.cambio_significativo, PR02.evaluacion_cambio); PR-13 (PR13.reentrenamiento) |
| ISO13485-7.3.10 | ISO 13485 §7.3.10 | Expediente de diseño y desarrollo por producto, con los registros de conformidad y de cambios | Aplica | COM-05 (COM05.ubicacion, texto); COM-20 (COM20.configuracion); COM-61 (COM61.historial) |
| ISO13485-7.4.1 | ISO 13485 §7.4.1 | Evaluación y selección de proveedores según su capacidad y el riesgo de lo que suministran; seguimiento y reevaluación | Aplica | PR-04 (PR04.proveedores); REG-06 (texto) |
| ISO13485-7.4.2 | ISO 13485 §7.4.2 | Información de compra, incluido el acuerdo de que el proveedor notifique los cambios antes de implantarlos | Aplica | PR-04 (PR04.acuerdos_proveedores); REG-06 (texto) |
| ISO13485-7.4.3 | ISO 13485 §7.4.3 | Verificación del producto comprado, proporcional al riesgo | Aplica | COM-22 (COM22.soup); PR-04 (PR04.verificacion_compras) |
| ISO13485-7.5.1 | ISO 13485 §7.5.1 | Control de la producción: procedimientos, infraestructura cualificada, seguimiento, liberación y registro por lote o versión | Aplica adaptada | COM-24 (COM24.criterios); PR-07 (PR07.liberacion) |
| ISO13485-7.5.2 | ISO 13485 §7.5.2 | Limpieza del producto | No aplica | INS-01 §2.1 (justificado) |
| ISO13485-7.5.3 | ISO 13485 §7.5.3 | Actividades de instalación, con criterios de aceptación y registros | Aplica adaptada | COM-22 (COM22.entorno); PR-07 (PR07.instalacion) |
| ISO13485-7.5.4 | ISO 13485 §7.5.4 | Actividades de servicio; análisis de los registros de servicio para detectar reclamaciones | Aplica adaptada | COM-25 (COM25.evaluacion, COM25.fuentes_problemas); PR-07 (PR07.mantenimiento) |
| ISO13485-7.5.5 | ISO 13485 §7.5.5 | Requisitos particulares para productos estériles | No aplica | INS-01 §2.1 (justificado) |
| ISO13485-7.5.6 | ISO 13485 §7.5.6 | Validación de procesos cuyo resultado no puede verificarse después, y del software usado en producción, proporcional al riesgo, con revalidación tras cambios | Aplica | COM-23 (COM23.equivalencia); PR-04 (PR04.validacion_herramientas); REG-12 (texto) |
| ISO13485-7.5.7 | ISO 13485 §7.5.7 | Validación de la esterilización y de los sistemas de barrera estéril | No aplica | INS-01 §2.1 (justificado) |
| ISO13485-7.5.8 | ISO 13485 §7.5.8 | Identificación del producto y de su estado; sistema UDI cuando lo exija la normativa; identificación de productos devueltos | Aplica adaptada | COM-24 (COM24.identificacion); COM-52 (COM52.identificacion) |
| ISO13485-7.5.9 | ISO 13485 §7.5.9 | Trazabilidad con el alcance que exija la normativa (requisitos adicionales para implantables) | Aplica | PR-07 (PR07.trazabilidad) |
| ISO13485-7.5.10 | ISO 13485 §7.5.10 | Propiedad del cliente, incluida la información confidencial de salud | Aplica | COM-70 (COM70.medidas); PR-14 (PR14.marco_seguridad) |
| ISO13485-7.5.11 | ISO 13485 §7.5.11 | Preservación del producto durante el procesamiento, almacenamiento y distribución | Aplica adaptada | COM-20 (COM20.configuracion); COM-24 (COM24.construccion); PR-04 (PR04.infraestructura) |
| ISO13485-7.6 | ISO 13485 §7.6 | Control de los equipos de seguimiento y medición; validación del software usado en seguimiento y medición; evaluar resultados previos si un equipo no es conforme | Aplica adaptada | PR-04 (PR04.validacion_herramientas); REG-12 (texto) |
| ISO13485-8.1 | ISO 13485 §8.1 | Planificar el seguimiento, la medición, el análisis y la mejora, incluidas las técnicas estadísticas | Aplica | COM-60 (COM60.contraste, COM60.indicadores, COM60.umbrales); PR-12 (PR12.indicadores) |
| ISO13485-8.2.1 | ISO 13485 §8.2.1 | Procedimiento de feedback con datos de producción y postproducción, como entrada a la gestión de riesgos | Aplica | COM-25 (COM25.fuentes_problemas); COM-60 (COM60.experiencia); PR-06 (PR06.experiencia_clinica); PR-08 (PR08.fuentes_datos) |
| ISO13485-8.2.2 | ISO 13485 §8.2.2 | Tratamiento de reclamaciones: recibir, decidir si es reclamación, investigar (o justificar no hacerlo), decidir la notificación, tratar el producto afectado y decidir correcciones o CAPA | Aplica | PR-10 (PR10.deteccion, PR10.reclamaciones); REG-01 (texto) |
| ISO13485-8.2.3 | ISO 13485 §8.2.3 | Procedimiento de notificación a las autoridades según los criterios regulatorios, con registros | Aplica | PR-10 (PR10.criterios_notificacion, PR10.evaluacion); REG-01 (texto) |
| ISO13485-8.2.4 | ISO 13485 §8.2.4 | Auditoría interna planificada según la importancia de los procesos y los resultados previos, con auditores que no auditan su propio trabajo | Aplica | PR-15 (PR15.auditores, PR15.programa, PR15.seguimiento, texto); REG-09 (texto); REG-10 (texto) |
| ISO13485-8.2.5 | ISO 13485 §8.2.5 | Seguimiento y medición de los procesos | Aplica | PR-12 (PR12.indicadores) |
| ISO13485-8.2.6 | ISO 13485 §8.2.6 | Seguimiento y medición del producto; no liberar hasta completar lo planificado; registrar la identidad de quien autoriza la liberación | Aplica | COM-24 (COM24.autorizacion, COM24.criterios); PR-07 (PR07.liberacion) |
| ISO13485-8.3.1 | ISO 13485 §8.3.1 | Procedimiento de control del producto no conforme: identificar, documentar, segregar, evaluar e investigar | Aplica | PR-16 (PR16.deteccion) |
| ISO13485-8.3.2 | ISO 13485 §8.3.2 | Producto no conforme antes de la entrega: eliminar la no conformidad, impedir su uso o aceptarlo por concesión justificada y autorizada | Aplica | COM-24 (COM24.concesion); PR-16 (PR16.concesion) |
| ISO13485-8.3.3 | ISO 13485 §8.3.3 | Producto no conforme detectado tras la entrega y procedimiento de avisos de seguridad, aplicable en cualquier momento | Aplica | PR-09 (PR09.usuarios); PR-10 (PR10.medidas_inmediatas); PR-16 (PR16.avisos, PR16.tras_entrega) |
| ISO13485-8.3.4 | ISO 13485 §8.3.4 | Reproceso con procedimiento que considera efectos adversos y verificación posterior | Aplica adaptada | COM-25 (COM25.modificaciones); PR-07 (PR07.mantenimiento); PR-16 (texto) |
| ISO13485-8.4 | ISO 13485 §8.4 | Análisis de datos con entradas mínimas: feedback, conformidad del producto, tendencias de procesos y producto, proveedores, auditorías e informes de servicio | Aplica | PR-12 (PR12.analisis_datos, texto) |
| ISO13485-8.5.1 | ISO 13485 §8.5.1 | Identificar e implantar los cambios necesarios para mantener la eficacia del SGC y la seguridad y el rendimiento del producto | Aplica | PR-03 (PR03.decisiones); PR-12 (texto) |
| ISO13485-8.5.2 | ISO 13485 §8.5.2 | Acción correctiva: causa raíz, verificación de que la acción no afecta negativamente al cumplimiento regulatorio ni a la seguridad y el rendimiento, y revisión de su eficacia | Aplica | PR-11 (PR11.analisis_causa, PR11.eficacia, PR11.no_afecta); REG-02 (texto) |
| ISO13485-8.5.3 | ISO 13485 §8.5.3 | Acción preventiva sobre causas de no conformidades potenciales | Aplica | PR-11 (PR11.origenes, PR11.preventiva); REG-02 (texto) |

## ISO 14971 por entregables

| Requisito | Fuente | Resumen | Aplicabilidad in-house | Cubierto por (documento y campo) |
|---|---|---|---|---|
| ISO14971-4.1-4.2 | ISO 14971 §4.1-4.2 | Proceso documentado de gestión de riesgos durante todo el ciclo de vida; la dirección define la política para fijar los criterios de aceptabilidad y revisa la idoneidad del proceso | Aplica | PR-05 (PR05.metodos, PR05.politica_aceptabilidad, PR05.revision_proceso) |
| ISO14971-4.3 | ISO 14971 §4.3 | Competencia de quienes gestionan los riesgos (conocimiento del producto, su uso clínico y las técnicas de gestión de riesgos), con registros | Aplica | COM-12 (COM12.equipo); PR-05 (PR05.responsables) |
| ISO14971-4.4 | ISO 14971 §4.4 | Plan de gestión de riesgos por producto: alcance y fases, responsabilidades, revisiones, criterios de aceptabilidad (incluido el riesgo residual global), verificación de las medidas y recogida de información de producción y postproducción | Aplica | COM-12 (COM12.actividades, COM12.alcance, COM12.criterios, COM12.equipo) |
| ISO14971-4.5 | ISO 14971 §4.5 | Expediente de gestión de riesgos con trazabilidad de cada peligro a su análisis, evaluación, control, verificación y riesgo residual | Aplica | COM-12 (texto) |
| ISO14971-5.2 | ISO 14971 §5.2 | Uso previsto y uso indebido razonablemente previsible | Aplica | COM-10 (COM10.uso_indebido_previsible) |
| ISO14971-5.3 | ISO 14971 §5.3 | Características cualitativas y cuantitativas del producto que pueden afectar a la seguridad | Aplica | COM-13 (COM13.caracteristicas_seguridad) |
| ISO14971-5.4-5.5 | ISO 14971 §5.4-5.5 | Identificación de peligros, secuencias de sucesos y situaciones peligrosas, y estimación del riesgo de cada una | Aplica | COM-13 (COM13.peligros, COM13.riesgos_ml) |
| ISO14971-6 | ISO 14971 §6 | Evaluación de cada riesgo frente a los criterios de aceptabilidad del plan | Aplica | COM-13 (COM13.peligros) |
| ISO14971-7.1 | ISO 14971 §7.1 | Análisis de opciones de control en orden de prioridad: diseño intrínsecamente seguro, medidas de protección, información para la seguridad | Aplica | COM-13 (COM13.opciones_control) |
| ISO14971-7.2 | ISO 14971 §7.2 | Implantación de las medidas de control y verificación de su implantación y de su eficacia | Aplica | COM-13 (COM13.verificacion_controles) |
| ISO14971-7.3-7.4 | ISO 14971 §7.3-7.4 | Evaluación del riesgo residual de cada peligro y, si no es aceptable, análisis beneficio-riesgo | Aplica | COM-13 (COM13.peligros); COM-14 (COM14.beneficio, COM14.riesgo_residual) |
| ISO14971-7.5-7.6 | ISO 14971 §7.5-7.6 | Riesgos introducidos por las propias medidas de control y comprobación de que se han considerado todas las situaciones peligrosas | Aplica | COM-13 (COM13.riesgos_derivados) |
| ISO14971-8 | ISO 14971 §8 | Evaluación del riesgo residual global frente al beneficio e información a los usuarios de los riesgos residuales significativos | Aplica | COM-14 (COM14.beneficio, COM14.conclusion, COM14.riesgo_residual); COM-52 (COM52.advertencias) |
| ISO14971-9 | ISO 14971 §9 | Revisión de la gestión de riesgos antes de la liberación e informe de gestión de riesgos aprobado | Aplica | COM-14 (COM14.conclusion) |
| ISO14971-10 | ISO 14971 §10 | Sistema para recoger y revisar información de producción y postproducción (incluido el estado de la técnica) y actuar sobre el expediente de riesgos | Aplica | COM-60 (COM60.experiencia, COM60.indicadores, COM60.umbrales); PR-08 (PR08.fuentes_datos) |

## IEC 62304 por entregables

| Requisito | Fuente | Resumen | Aplicabilidad in-house | Clases (IEC 62304) | Cubierto por (documento y campo) |
|---|---|---|---|---|---|
| IEC62304-4.3 | IEC 62304 §4.3 | Clasificación de seguridad del software (A, B o C) según el daño al que puede contribuir, con su justificación | Aplica | A, B, C | COM-20 (COM20.clase_seguridad, texto) |
| IEC62304-4.4 | IEC 62304 §4.4 | Software heredado (no desarrollado con esta norma): evaluación de riesgos, anomalías conocidas y documentación de la brecha | Aplica si procede | A, B, C | COM-20 (COM20.legado) |
| IEC62304-5.1 | IEC 62304 §5.1 | Plan de desarrollo: procesos, entregables, trazabilidad, verificación, gestión de riesgos, documentación y configuración (integración y elementos de soporte en B y C; normas, métodos y herramientas en C) | Aplica | A, B, C | COM-20 (COM20.ciclo, COM20.configuracion, COM20.normas); PR-07 (PR07.herramientas, PR07.modelo_desarrollo) |
| IEC62304-5.2 | IEC 62304 §5.2 | Requisitos del software documentados y verificados, incluidos los de control de riesgos (B y C) y la reevaluación del análisis de riesgos | Aplica | A, B, C | COM-21 (COM21.funcionales, COM21.rendimiento, COM21.revision, COM21.riesgos, COM21.seguridad_datos) |
| IEC62304-5.3 | IEC 62304 §5.3 | Arquitectura: elementos, interfaces, requisitos funcionales y de entorno de cada SOUP, verificación de la arquitectura (segregación para control de riesgos en C) | Aplica | B, C | COM-22 (COM22.arquitectura, COM22.soup, COM22.verificacion_arquitectura) |
| IEC62304-5.4 | IEC 62304 §5.4 | Descomposición en unidades (B y C) y diseño detallado de cada unidad e interfaz (C) | Aplica | B, C | COM-22 (COM22.diseno_detallado, COM22.unidades) |
| IEC62304-5.5 | IEC 62304 §5.5 | Implementación de unidades y su verificación con criterios de aceptación (verificación en B y C; criterios adicionales en C) | Aplica | A, B, C | COM-23 (COM23.estrategia); PR-07 (PR07.verificacion) |
| IEC62304-5.6 | IEC 62304 §5.6 | Integración de unidades y pruebas de integración, con regresión y registro de resultados | Aplica | B, C | COM-23 (COM23.estrategia); PR-07 (PR07.verificacion) |
| IEC62304-5.7 | IEC 62304 §5.7 | Pruebas del sistema de software frente a cada requisito, gestión de anomalías, repetición tras cambios y registro de resultados | Aplica | A, B, C | COM-23 (COM23.estrategia, COM23.resultados, COM23.trazabilidad) |
| IEC62304-5.8 | IEC 62304 §5.8 | Liberación: verificación completa, anomalías residuales conocidas documentadas y evaluadas, versión documentada, cómo se construyó, archivo y entrega fiable | Aplica | A, B, C | COM-24 (COM24.concesion, COM24.construccion, COM24.criterios, COM24.identificacion, COM24.notas) |
| IEC62304-6.1 | IEC 62304 §6.1 | Plan de mantenimiento: recepción y evaluación del feedback, criterios para decidir si un problema es de seguridad, uso de los procesos de problemas y cambios, gestión de las actualizaciones de SOUP | Aplica | A, B, C | COM-25 (COM25.fuentes_problemas, COM25.soup_actualizaciones); PR-07 (PR07.mantenimiento) |
| IEC62304-6.2 | IEC 62304 §6.2 | Análisis de problemas y de solicitudes de modificación: seguimiento del feedback, informes de problema, análisis de impacto, aprobación y comunicación a usuarios y autoridades | Aplica | A, B, C | COM-25 (COM25.evaluacion, COM25.modificaciones) |
| IEC62304-6.3 | IEC 62304 §6.3 | Implementación de modificaciones con el proceso de desarrollo y nueva liberación | Aplica | A, B, C | COM-25 (COM25.modificaciones) |
| IEC62304-7.1 | IEC 62304 §7.1 | Análisis del software que puede contribuir a situaciones peligrosas, incluidas las anomalías publicadas de los SOUP, y de sus causas | Aplica | B, C | COM-13 (COM13.peligros); COM-22 (COM22.soup) |
| IEC62304-7.2-7.3 | IEC 62304 §7.2-7.3 | Medidas de control de riesgos implementadas en software (como requisitos) y verificación de cada una, con trazabilidad | Aplica | B, C | COM-13 (COM13.verificacion_controles); COM-21 (COM21.riesgos); COM-23 (COM23.trazabilidad) |
| IEC62304-7.4 | IEC 62304 §7.4 | Gestión de riesgos de los cambios del software: si afectan a la seguridad, a las medidas existentes o introducen nuevas causas | Aplica | A, B, C | COM-25 (COM25.modificaciones); PR-02 (PR02.evaluacion_cambio) |
| IEC62304-8.1 | IEC 62304 §8.1 | Identificación de la configuración: elementos de configuración, SOUP (nombre, fabricante, versión) y documentación de la configuración del sistema | Aplica | A, B, C | COM-20 (COM20.configuracion); COM-22 (COM22.soup); COM-24 (COM24.identificacion) |
| IEC62304-8.2 | IEC 62304 §8.2 | Control de cambios de los elementos de configuración: aprobación, implementación, verificación y trazabilidad | Aplica | A, B, C | PR-02 (PR02.aprobacion_cambios); REG-04 (texto) |
| IEC62304-8.3 | IEC 62304 §8.3 | Registro del estado de la configuración e historial de cambios | Aplica | A, B, C | COM-61 (COM61.historial) |
| IEC62304-9.1-9.4 | IEC 62304 §9.1-9.4 | Informes de problema (tipo, alcance, criticidad), investigación de causas y de su relevancia para la seguridad, aviso a las partes afectadas y uso del control de cambios | Aplica | A, B, C | COM-25 (COM25.evaluacion, COM25.fuentes_problemas); PR-10 (PR10.deteccion) |
| IEC62304-9.5-9.8 | IEC 62304 §9.5-9.8 | Registros de problemas, análisis de tendencias, verificación de la resolución y contenido de la documentación de pruebas | Aplica | A, B, C | COM-23 (COM23.resultados); COM-25 (COM25.modificaciones, COM25.tendencias) |

## Requisitos legales (vinculantes)

| Requisito | Fuente | Resumen | Capa | Documentos |
|---|---|---|---|---|
| MDR-5.5 | MDR art. 5.5 (encabezado) | Los productos in-house deben cumplir los requisitos generales de seguridad y funcionamiento (RGSF) del anexo I | comunicacion | COM-11 |
| MDR-5.5-a | MDR art. 5.5.a | Los productos no se transfieren a otra entidad jurídica | ambas | COM-10, PR-02 |
| MDR-5.5-b | MDR art. 5.5.b | Fabricación y uso bajo un sistema de gestión de la calidad adecuado | institucional | INS-01 |
| MDR-5.5-c | MDR art. 5.5.c | Justificación de que las necesidades del grupo de pacientes no pueden satisfacerse (o no con el nivel de rendimiento adecuado) con un producto equivalente del mercado | comunicacion | COM-02, COM-60, PR-08, REG-03, REG-07 |
| MDR-5.5-d | MDR art. 5.5.d | Facilitar a la autoridad competente, cuando lo solicite, información sobre el uso de los productos | institucional | PR-01, PR-09 |
| MDR-5.5-e | MDR art. 5.5.e | Declaración pública: nombre y dirección del centro, datos para identificar los productos, declaración de cumplimiento de los RGSF (o cuáles no se cumplen plenamente y por qué) | institucional | INS-04 |
| MDR-5.5-f | MDR art. 5.5.f | Documentación sobre instalaciones, proceso de fabricación, diseño y datos de rendimiento, incluida la finalidad prevista, suficientemente detallada para que la autoridad compruebe el cumplimiento de los RGSF | comunicacion | COM-01, COM-03, COM-05, COM-10 |
| MDR-5.5-g | MDR art. 5.5.g | Medidas para que todos los productos se fabriquen conforme a la documentación | ambas | COM-24, INS-01, PR-01, PR-07 |
| MDR-5.5-h | MDR art. 5.5.h | Revisar la experiencia adquirida con el uso clínico y adoptar las acciones correctivas necesarias | ambas | COM-25, COM-60, PR-06, PR-08, PR-10, PR-11, REG-03 |
| MDR-ANEXO-I | MDR anexo I | Requisitos generales de seguridad y funcionamiento (incl. 17 sistemas electrónicos programables y 23 información) | comunicacion | COM-11, COM-13, COM-14, COM-20, COM-21, COM-22, COM-23, COM-41, COM-50, COM-51, COM-52, COM-53, INS-05 |
| SGC-a | MDR art. 10.9.a (modelo MDCG 2023-1) | Estrategia de cumplimiento normativo, incluida la gestión de las modificaciones | institucional | COM-61, INS-01, PR-02, REG-04, REG-11 |
| SGC-b | MDR art. 10.9.b | Identificación de los RGSF aplicables y de las opciones para cumplirlos | ambas | COM-11, INS-05, PR-07 |
| SGC-c | MDR art. 10.9.c | Responsabilidad de la dirección | institucional | INS-01, INS-02, PR-03, REG-08 |
| SGC-d | MDR art. 10.9.d | Gestión de recursos, incluida la selección y el control de proveedores | institucional | COM-22, PR-04, REG-05, REG-06, REG-12 |
| SGC-e | MDR art. 10.9.e; anexo I sección 3 | Gestión de riesgos | ambas | COM-12, COM-13, COM-14, COM-50, PR-05, PR-13 |
| SGC-f | MDR art. 10.9.f | Evaluación clínica (adaptada: validación clínica y seguimiento de la experiencia clínica) | ambas | COM-40, COM-41, COM-42, PR-06 |
| SGC-g | MDR art. 10.9.g | Realización del producto: planificación, diseño, desarrollo, producción y servicio | ambas | COM-20, COM-21, COM-22, COM-23, COM-24, COM-25, COM-30, COM-31, COM-32, COM-50, PR-07, PR-13 |
| SGC-i | MDR art. 10.9.i | Seguimiento tras la puesta en servicio | ambas | COM-60, PR-08, REG-03 |
| SGC-j | MDR art. 10.9.j | Comunicación con la autoridad competente y los usuarios | institucional | PR-09 |
| SGC-k | MDR art. 10.9.k | Notificación de incidentes graves y acciones correctivas de seguridad | institucional | INS-03, PR-10, PR-16, REG-01 |
| SGC-l | MDR art. 10.9.l | Acciones correctivas y preventivas y verificación de su eficacia | institucional | PR-11, PR-16, REG-02, REG-10 |
| SGC-m | MDR art. 10.9.m | Seguimiento y medición, análisis de datos y mejora | institucional | PR-03, PR-12, PR-15, REG-08, REG-09, REG-10 |
| RD-9.1 | RD 192/2023 art. 9.1 | Solo hospitales (RD 1277/2003) pueden fabricar in-house | institucional | INS-01 |
| RD-9.3 | RD 192/2023 art. 9.3 | Prohibido fabricar in-house productos de clase IIb, III e implantables | comunicacion | COM-04, COM-10, PR-02 |
| RD-9.4 | RD 192/2023 art. 9.4 | Prohibida la subcontratación de cualquier actividad de fabricación | ambas | COM-04, PR-02, PR-04, REG-06 |
| RD-9.5 | RD 192/2023 art. 9.5 | Designar persona responsable de los procedimientos y comunicarla a la AEMPS | institucional | INS-02 |
| RD-9.6-7 | RD 192/2023 art. 9.6 y 9.7 | Prohibida la venta al público y la venta o cesión a terceros | ambas | COM-10, PR-02 |
| RD-9.8 | RD 192/2023 art. 9.8 | Comunicación previa a la AEMPS con persona responsable, declaración 5.5.e y documentación 5.5.c, d y f | comunicacion | COM-01, COM-02, COM-03, COM-04, PR-02, PR-09 |
| RD-9.10 | RD 192/2023 art. 9.10 | Comunicar a la AEMPS cualquier modificación de los datos y el cese de la actividad | ambas | COM-61, PR-02, PR-09, REG-04 |
| RD-35.2 | RD 192/2023 art. 35.2 | Los profesionales notifican los incidentes graves a la AEMPS | institucional | PR-10, REG-01 |
| RD-35.3 | RD 192/2023 art. 35.3 | El centro designa responsable de vigilancia y lo comunica a autoridades sanitarias y AEMPS | institucional | INS-03, PR-10 |
| AEMPS-5.1 | Instrucción AEMPS, apdo. 5.1 | Documentación de la instalación (para software: infraestructura, entornos, equipos) | ambas | COM-03, COM-22, COM-51, COM-53, PR-04 |
| AEMPS-5.2 | Instrucción AEMPS, apdo. 5.2 | Documentación del proceso de fabricación: procedimientos del SGC, gestión de riesgos, diseño y validación del software, trazabilidad, proveedores, archivo | ambas | COM-03, COM-05, COM-12, COM-13, COM-20, COM-22, COM-23, COM-24, INS-01, PR-01, PR-04, PR-05, PR-07 |
| AEMPS-5.3 | Instrucción AEMPS, apdo. 5.3 | Datos de diseño y rendimiento: descripción, finalidad, principio de funcionamiento, RGSF y normas, datos preclínicos/clínicos, ciberseguridad, etiquetado e instrucciones | comunicacion | COM-01, COM-03, COM-10, COM-11, COM-30, COM-31, COM-40, COM-41, COM-51, COM-52 |
| AEMPS-5.4 | Instrucción AEMPS, apdo. 5.4 | Seguimiento de la experiencia clínica: incidentes, reclamaciones, CAPA, vigilancia continua de equivalentes con marcado CE y evaluación anual del beneficio y de la necesidad de seguir fabricando | ambas | COM-03, COM-60, PR-06, PR-08, REG-01, REG-03, REG-07 |
| AEMPS-VIG | Instrucción AEMPS, apdo. 5 (vigilancia) | Incidentes graves por NotificaPS indicando que es in-house; acciones correctivas de seguridad previstas comunicadas antes a psvigilancia@aemps.es | institucional | PR-10, REG-01 |
| AEMPS-12-A | Instrucción AEMPS, apdo. 12.A | Alta del hospital en la aplicación: coordinador, persona responsable y declaración pública única (anexo I) mantenida al día | institucional | INS-02, INS-04, PR-09 |
| AEMPS-12-B | Instrucción AEMPS, apdo. 12.B y 10 | Comunicación por servicio y producto: datos de instalación, servicio, producto; justificación de no alternativa; descripción; declaración de disponibilidad (anexo II); justificante de tasa | comunicacion | COM-01, COM-02, COM-04, PR-02, PR-09 |
| AEMPS-12-CE | Instrucción AEMPS, apdo. 12.C y 12.E | Modificaciones y cese se comunican en la aplicación; la AEMPS decide si un cambio requiere nueva comunicación | ambas | COM-61, PR-02, PR-09, REG-04 |
| AEMPS-TASA | Instrucción AEMPS, apdo. 10; Ley de tasas (epígrafe vigente) | Tasa por comunicación; presentar en el mes siguiente al pago | comunicacion | COM-04, PR-09 |
| AEMPS-ANEXO-I | Instrucción AEMPS, anexo I | Modelo de declaración pública: hospital, dirección, forma y lugar de publicación, tabla de productos, firma de la persona responsable | institucional | INS-04 |
| AEMPS-ANEXO-II | Instrucción AEMPS, anexo II | Modelo de declaración de disponibilidad de la documentación 5.1-5.4, entrega en 15 días | comunicacion | COM-03 |
| AEMPS-ANEXO-III | Instrucción AEMPS, anexo III | Lista de comprobación de RGSF: aplicable sí/no, justificación y métodos, documentos y localización | comunicacion | COM-11 |
| AIA-6.1 | AI Act art. 6.1; MDCG 2025-6 | Justificar que el producto in-house (sin organismo notificado) no es sistema de IA de alto riesgo por el art. 6.1 | comunicacion | COM-31, COM-71, PR-13 |
| AIA-5 | AI Act art. 5 | Ausencia de prácticas de IA prohibidas | comunicacion | COM-71, PR-13 |
| AIA-4 | AI Act art. 4 | Alfabetización en IA del personal que opera o usa el sistema | ambas | COM-71, PR-04, PR-13, REG-05 |
| AIA-50 | AI Act art. 50 | Obligaciones de transparencia cuando apliquen (interacción con personas, contenido generado) | comunicacion | COM-52, COM-71, PR-13 |
| RGPD-35 | RGPD art. 35; LOPDGDD | Evaluación de impacto en protección de datos cuando proceda; base jurídica del tratamiento | comunicacion | COM-70 |
| RGPD-25-32 | RGPD arts. 25 y 32; ENS | Protección de datos desde el diseño y seguridad del tratamiento | comunicacion | COM-30, COM-51, COM-70, PR-14 |

## Normas técnicas (estado de la técnica)

| Requisito | Fuente | Resumen | Capa | Documentos |
|---|---|---|---|---|
| ISOTS24971-2 | ISO/TS 24971-2:2026 | Riesgos específicos de ML (datos, sesgo, sobreajuste, deriva, interpretabilidad, interacción humano-IA) aplicados a cada cláusula de la ISO 14971 | comunicacion | COM-13, PR-05 |
| IEC82304-1-4 | IEC 82304-1 §4 | Requisitos de uso del producto, evaluación inicial de riesgos y su verificación | comunicacion | COM-21 |
| IEC82304-1-6 | IEC 82304-1 §6 | Validación del producto de software de salud frente a los requisitos de uso (plan, ejecución, informe) | comunicacion | COM-40, COM-41 |
| IEC82304-1-7 | IEC 82304-1 §7 | Identificación del producto y documentos de acompañamiento (instrucciones de uso, descripción técnica) | comunicacion | COM-52 |
| IEC82304-1-8 | IEC 82304-1 §8 | Actividades post-comercialización: mantenimiento, revalidación, comunicación de seguridad y retirada del producto | comunicacion | COM-25, COM-60 |
| IEC62366-1-5.1-5.4 | IEC 62366-1 §5.1-5.4 | Especificación de uso, características de la interfaz relacionadas con la seguridad, peligros conocidos y escenarios de uso relacionados con peligros | comunicacion | COM-50 |
| IEC62366-1-5.5-5.7 | IEC 62366-1 §5.5-5.7 | Selección de escenarios para evaluación sumativa, especificación de la interfaz y plan de evaluación | comunicacion | COM-50 |
| IEC62366-1-5.8-5.9 | IEC 62366-1 §5.8-5.9 | Evaluación formativa y sumativa de la usabilidad; expediente de ingeniería de usabilidad | comunicacion | COM-50 |
| IEC81001-5-1-REQ | IEC 81001-5-1 (requisitos y diseño) | Requisitos de seguridad, modelado de amenazas, diseño seguro y defensa en profundidad | comunicacion | COM-51 |
| IEC81001-5-1-IMP | IEC 81001-5-1 (implementación y pruebas) | Codificación segura, revisión, pruebas de mitigación de amenazas, de vulnerabilidades y de penetración | comunicacion | COM-51 |
| IEC81001-5-1-REL | IEC 81001-5-1 (liberación y mantenimiento) | Documentación de seguridad, lista de componentes (SBOM), gestión de vulnerabilidades y actualizaciones de seguridad | ambas | COM-22, COM-25, COM-51, PR-14 |
| IEC80001-1-ORG | IEC 80001-1:2021 | La organización sanitaria aplica gestión de riesgos antes, durante y después de conectar un sistema TI de salud a su infraestructura (seguridad, eficacia y protección) | institucional | PR-14 |
| IEC80001-1-PROD | IEC 80001-1:2021 | Evaluación de riesgos de la conexión de cada producto a la red y sistemas del hospital, con las partes implicadas | comunicacion | COM-53 |
| ENS-SIS | RD 311/2022 (ENS) | Categorización del sistema y medidas de seguridad; certificación si la categoría es MEDIA o ALTA (sector público) | ambas | COM-51, COM-53, PR-14 |

## Guías regulatorias y de buenas prácticas

| Requisito | Fuente | Resumen | Capa | Documentos |
|---|---|---|---|---|
| MDCG2019-16-OPER | MDCG 2019-16 rev.1 | Información de seguridad para usuarios y operadores TI: requisitos mínimos del entorno, configuración segura, responsabilidades compartidas | comunicacion | COM-51, COM-52 |
| MDCG2020-1-VCA | MDCG 2020-1 §4.2 | Asociación clínica válida entre la salida y la condición clínica | comunicacion | COM-40, PR-06 |
| MDCG2020-1-TEC | MDCG 2020-1 §4.3 | Rendimiento técnico: exactitud, fiabilidad, precisión y reproducibilidad de la salida | comunicacion | COM-23, COM-31, PR-06 |
| MDCG2020-1-CLI | MDCG 2020-1 §4.4 | Rendimiento clínico: salida clínicamente relevante en la población y entorno previstos | comunicacion | COM-40, COM-41, PR-06 |
| GMLP-1 | IMDRF N88 principio 1 | Experiencia multidisciplinar durante todo el ciclo de vida | comunicacion | COM-32 |
| GMLP-2 | IMDRF N88 principio 2 | Buenas prácticas de ingeniería de software y de seguridad | comunicacion | COM-32 |
| GMLP-3 | IMDRF N88 principio 3 | Participantes y conjuntos de datos representativos de la población prevista | comunicacion | COM-30, COM-32 |
| GMLP-4 | IMDRF N88 principio 4 | Conjuntos de entrenamiento independientes de los de prueba | comunicacion | COM-30, COM-32 |
| GMLP-5 | IMDRF N88 principio 5 | Conjuntos de referencia basados en los mejores métodos disponibles | comunicacion | COM-30, COM-32 |
| GMLP-6 | IMDRF N88 principio 6 | Diseño del modelo adaptado a los datos disponibles y que refleja el uso previsto | comunicacion | COM-31, COM-32 |
| GMLP-7 | IMDRF N88 principio 7 | Foco en el rendimiento del equipo humano-IA | comunicacion | COM-32, COM-41, COM-50 |
| GMLP-8 | IMDRF N88 principio 8 | Pruebas que demuestran el rendimiento en condiciones clínicamente relevantes | comunicacion | COM-32, COM-40, COM-41 |
| GMLP-9 | IMDRF N88 principio 9 | Información clara y esencial para los usuarios | comunicacion | COM-32, COM-52 |
| GMLP-10 | IMDRF N88 principio 10 | Seguimiento del rendimiento de los modelos desplegados y gestión de los riesgos del reentrenamiento | comunicacion | COM-32, COM-60 |

## Guías de comunicación de resultados

| Requisito | Fuente | Resumen | Capa | Documentos |
|---|---|---|---|---|
| REP-TRIPOD-AI | TRIPOD+AI (BMJ 2024) | Informe completo de desarrollo y validación del modelo predictivo (27 ítems) | comunicacion | COM-42 |
| REP-DECIDE-AI | DECIDE-AI (BMJ 2022) | Informe de la evaluación clínica temprana en vivo, incluidos factores humanos y seguridad | comunicacion | COM-42 |

