# Normas, armonización y certificaciones para software sanitario e IA in-house

## 1. Qué es obligatorio y qué no

Para un producto in-house (MDR art. 5.5), **ninguna norma técnica ni certificación es obligatoria**. Lo obligatorio es:

- cumplir los RGSF del anexo I, que exigen tener en cuenta el **estado de la técnica**;
- tener un SGC **adecuado** (MDR 5.5.b), sin exigencia de certificación;
- y el resto de condiciones del art. 5.5 y del art. 9 del RD 192/2023.

Las normas son la forma más defendible de demostrar ese estado de la técnica. Hay dos tipos:

| Situación | Efecto | Ejemplos (verificar en la lista vigente del DOUE) |
|---|---|---|
| **Armonizada** para el MDR | Presunción de conformidad con los requisitos que cubre | EN ISO 13485:2016+A11:2021, EN ISO 14971:2019+A11:2021 |
| **No armonizada** | Se aplica como estado de la técnica; conviene declarar versión y justificar las desviaciones | IEC 62304:2006+A1:2015, IEC 62366-1, IEC 81001-5-1, IEC 82304-1, IEC 80001-1 |

La lista de normas armonizadas cambia unas dos veces al año. Antes de firmar un documento, compruébala en la Decisión de Ejecución (UE) 2021/1182 consolidada.

**IEC 62304, 2.ª edición.** Amplía el alcance a todo el software de salud, sustituye las clases A, B y C por niveles de rigor y añade un ciclo de IA. Sigue en borrador: el IEC prevé publicarla hacia finales de 2028. Hasta entonces se aplica la versión 2006+A1:2015.

## 2. Normas y guías por área

| Área | Norma o guía principal | Complementarias | Plantillas |
|---|---|---|---|
| Sistema de calidad | ISO 13485 | ISO 9001; ISO/TR 80002-2 (validación de herramientas); ISO 19011 (auditoría) | INS-01, PR-01 a PR-04, PR-07 a PR-12, PR-15, PR-16, COM-05, REG-01 a REG-12 |
| Gestión de riesgos | ISO 14971 + ISO/TR 24971 | **ISO/TS 24971-2:2026** (ML; no aplica a LLM ni IA generativa); AAMI TIR34971 / BS AAMI 34971:2023 | PR-05, COM-12 a COM-14 |
| Ciclo de vida del software | IEC 62304:2006+A1:2015 | IEC 82304-1 (producto de software de salud); ISO/IEC 5338 (ciclo de vida de IA) | PR-07, COM-20 a COM-25 |
| Datos para IA | IEC PAS 63621:2026 | ISO/IEC 5259 (calidad de datos) | PR-13, COM-30 |
| Buenas prácticas de ML | IMDRF N88 (GMLP, 2025) | Cuestionario Team-NB / IG-NB sobre IA (2024) | COM-32 |
| Evidencia clínica | MDCG 2020-1 | TRIPOD+AI, DECIDE-AI, SPIRIT-AI / CONSORT-AI | PR-06, COM-40 a COM-42 |
| Usabilidad | IEC 62366-1 | — | COM-50 |
| Ciberseguridad del producto | IEC 81001-5-1 | MDCG 2019-16 rev.1 | COM-51 |
| Red y operación TI | IEC 80001-1 | ENS (RD 311/2022), ISO/IEC 27001 | PR-14, COM-53 |
| Gobierno de la IA | ISO/IEC 42001 | ISO/IEC 23894; EN 18286:2026 (sistema de calidad del AI Act, solo para IA de alto riesgo) | PR-13, COM-71 |
| Seguridad del paciente | UNE 179003 | — | PR-10 |

## 3. Certificaciones que puede plantearse un hospital

Todas son **voluntarias** a efectos del art. 5.5. Aportan credibilidad ante la AEMPS, la dirección y los posibles socios industriales.

| Certificación | Qué certifica | Valor para in-house | Comentario |
|---|---|---|---|
| **ISO 13485** | SGC de productos sanitarios | Alto | Es la referencia natural del SGC in-house. Su alcance puede limitarse a la unidad que desarrolla el software. Facilita el paso futuro a marcado CE |
| **ENS** (RD 311/2022) | Seguridad de los sistemas de información | Alto, y **obligatorio** en el sector público | Si el producto corre en sistemas de categoría MEDIA o ALTA, esos sistemas necesitan certificación de conformidad |
| **ISO/IEC 27001** | Sistema de gestión de la seguridad de la información | Medio-alto | Complementa al ENS |
| **ISO/IEC 42001** | Sistema de gestión de la IA | Medio | Gobierno organizativo de la IA. No sustituye al SGC de producto: la propia Comisión advierte que sus objetivos no se alinean con el sistema de calidad que exige el AI Act |
| **UNE 179003** | Gestión de riesgos para la seguridad del paciente | Medio | Integra los incidentes del software en el sistema de seguridad del paciente |
| **ISO 9001** | Sistema de gestión de la calidad general | Bajo-medio | Útil si ya existe; no cubre los requisitos específicos de productos sanitarios |

IEC 62304, IEC 62366-1, IEC 81001-5-1 e ISO 14971 no son normas de sistema de gestión, así que no tienen certificación propia del sistema. Algunas entidades ofrecen evaluaciones de conformidad voluntarias de procesos o productos, pero no son necesarias.

## 4. Recomendación de prioridad para un hospital que empieza

1. Aplicar ISO 13485, ISO 14971 e IEC 62304 como base del SGC, aunque sin certificar. Las plantillas están alineadas con ISO 13485 subcláusula a subcláusula (`normativa/requisitos.yaml`), y `mdr.py autoauditoria` permite un simulacro antes de la primera auditoría interna (PR-15). Esto prepara el terreno para una certificación, pero no la sustituye: hasta tener el certificado, lo correcto es decir que el SGC "toma ISO 13485 como referencia", no que es "conforme".
2. Asegurar la cobertura del ENS para los sistemas donde corren los productos.
3. Añadir ISO/TS 24971-2, IEC PAS 63621 y GMLP para los productos con IA.
4. Plantear la certificación ISO 13485 de la unidad cuando haya varios productos en servicio o se prevea el paso a marcado CE.
5. ISO/IEC 42001 si el hospital quiere un gobierno de la IA que incluya también la IA que no es producto sanitario.
