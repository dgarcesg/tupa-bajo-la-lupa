# TUPA bajo la lupa

Una herramienta de uso público para que los emprendedores sepan si lo que les solicita su municipalidad para obtener su licencia de funcionamiento (i) se encuentra permitido por la ley y/o (ii) ha sido declarado barrera burocrática ilegal con efectos generales por el INDECOPI. 

App: https://tupa-bajo-la-lupa.streamlit.app/ · Licencia: [MIT](LICENSE) · [English version](#english-version)


## 1. El problema

Los emprendedores se enfrentan constantemente a trabas burocráticas en la obtención de una licencia de funcionamiento para iniciar sus negocios, pero pocos saben que existe todo un régimen normativo para que las entidades se abstengan de exigir determinada documentación. Este régimen comprende una serie de normas (p. ej., la Ley del Procedimiento Administrativo General, el Decreto Legislativo 1246 sobre simplificación administrativa, la Ley Marco de Licencia de Funcionamiento) e incluso un órgano resolutivo dedicado exclusivamente a evaluar estas exigencias, e inaplicarlas, en caso determine que estas son ilegales y/o carentes de razonabilidad. 

En efecto, el Decreto Legislativo No. 1256, Ley de Prevención y Eliminación de Barreras Burocráticas faculta al INDECOPI a declarar que una determinada exigencia es ilegal cuando la entidad carece de competencias para imponerla, cuando no ha sido aprobada siguiendo el proceso establecido a nivel legal, o cuando es contraria a una norma de mayor jerarquía. Asimismo, puede declararla carente de razonabilidad cuando es arbitraria o desproporcional. 

Cuando el INDECOPI declara una exigencia ilegal o carente de razonabilidad con efectos generales, el mandato de inaplicación se extiende a la totalidad de administrados, siendo el cumplimiento de dicha disposición inexigible desde el día siguiente de la publicación de la decisión del INDECOPI en el Diario Oficial El Peruano.  

 De la revisión de estos antecedentes, el problema es claro. La información está repartida entre el marco normativo vigente y las publicaciones del Diario Oficial El Peruano. Este boletín es de acceso público, pero una resolución que declara una barrera burocrática se pierde fácilmente entre todas las normas que se publican cada día. No hay una forma simple de responder "¿me pueden pedir esto en mi distrito?". 
 
 Por eso muchos emprendedores siguen cumpliendo, o pagando, exigencias que ya fueron declaradas barrera.

## 2. La intervención

Teniendo en cuenta este contexto, se ha desarrollado la herramienta TUPA bajo la lupa. "TUPA" son las siglas de Texto Único de Procedimientos Administrativos, el documento en el que cada entidad, incluidas las municipalidades, debe consignar sus procedimientos y los requisitos que exige para cada uno. El nombre alude justamente a revisar con lupa lo que se le exige al emprendedor.

Esta herramienta consiste en una aplicación web gratuita en la que el emprendedor describe, con sus propias palabras, su distrito, su negocio y lo que le pide la municipalidad para obtener la licencia de funcionamiento. La herramienta identifica cada requisito y lo contrasta con dos fuentes: (i) las normas que regulan qué se puede exigir y (ii) una base de datos de las medidas que el INDECOPI declaró barrera burocrática con efectos generales, construida a partir de las resoluciones publicadas en el Diario Oficial El Peruano.

Para construir la herramienta para este demo, se recolectó la información de las resoluciones en las que el INDECOPI declaró barreras burocráticas impuestas por municipalidades, publicadas entre 2017 y el 10 de noviembre de 2026, a partir del buscador del Diario Oficial El Peruano y del listado de resoluciones con efectos generales del INDECOPI. Como una misma resolución puede declarar varias barreras, la información se desagregó por medida: en total, 530 medidas contenidas en 222 resoluciones. Luego, cada medida se revisó para determinar si tiene efectos generales, a qué municipalidad corresponde y si sigue vigente. Así, 396 medidas quedaron asociadas a la Municipalidad Metropolitana de Lima y a 36 municipalidades distritales; las 134 restantes, de fuera de Lima Metropolitana, se mantienen solo como precedente. Finalmente, las medidas de Lima se clasificaron, mediante palabras clave, por tipo de exigencia (condiciones técnicas u operativas, documentos, prohibiciones de ubicación o actividad, plazos, horarios y cobros).

Cuando el emprendedor hace una consulta, la herramienta envía su texto a la API de Claude, el modelo de lenguaje de Anthropic, que identifica el distrito, el giro del negocio y cada requisito. Para cada requisito, un buscador selecciona los artículos pertinentes de las normas aplicables y las medidas más parecidas de la base de datos de resoluciones. Con esa información, Claude evalúa el requisito y cita la norma aplicable, y el código verifica que la cita figure palabra por palabra en el artículo; si no figura, no se muestra. El rojo, en cambio, no lo decide la IA sino una regla fija: solo se asigna cuando el requisito corresponde a una medida del mismo distrito, con efectos generales, vigente y que ya surte efecto, es decir, desde el día siguiente de su publicación en el Diario Oficial El Peruano.

Así, como resultado de cada consulta, el emprendedor recibe un semáforo por cada requisito:

- 🔴 Rojo: INDECOPI declaró esa medida barrera burocrática con efectos generales para su distrito, y la declaración ya surte efecto. La app muestra la resolución de INDECOPI y el artículo 8 del Decreto Legislativo 1256.
- 🟡 Ámbar: hay resoluciones de INDECOPI sobre otros distritos, o normas que podrían sustentar su ilegalidad. Se muestran con su base legal.
- 🟢 Verde: la norma permite pedirlo.


![El semáforo con la resolución de INDECOPI](docs/capturas/2_semaforo.png)

## 3. Salvaguardas

- La decisión legal no la toma la IA. El rojo solo aparece cuando hay una resolución publicada, con efectos generales para ese distrito, vigente y que ya surte efecto.
- Citas verificables. El sistema comprueba que cada cita esté palabra por palabra en la norma.
- Privacidad. Antes de enviar el texto a Claude se reemplazan DNI, RUC, teléfonos y correos.
- Uso acotado. Cada visitante puede hacer hasta 5 consultas, hay un máximo de 60 al día y la cuenta de la API tiene un tope de gasto.
- Orientación, no asesoría legal. Los casos complejos deben verse con un abogado.

## 4. Limitaciones

- Actualización. Los datos están al 10/11/2026. 
- Alcance. El demo solo cubre la licencia de funcionamiento en Lima Metropolitana. Las medidas de fuera de Lima solo sirven como precedente.
- El ámbar no es una conclusión. Es una señal de que vale la pena revisar el caso.
- Sin evaluación todavía. No hay datos de uso real ni una evaluación de impacto.
- Cumplimiento. Aun con un rojo, la municipalidad puede seguir exigiendo la medida, y la persona tiene que hacer valer la resolución por su cuenta.

## 5. Implicancias de política y próximos pasos

- Datos abiertos. Un registro estructurado y consultable de las medidas con efectos generales, por municipalidad y tipo de exigencia y enlazado a su publicación en el Diario Oficial El Peruano, resolvería parte del problema. Este proyecto muestra que es factible.
- Llevar la información al momento del trámite. INDECOPI o las propias municipalidades podrían ofrecer la herramienta en la ventanilla o en el TUPA digital.
- Medir el cumplimiento. Cruzar los TUPA vigentes con las medidas declaradas permitiría detectar qué municipalidades siguen exigiéndolas.


## 6. Cómo funciona

```mermaid
flowchart LR
    U["Texto del emprendedor"] --> A["Anonimiza<br/>ai/llm.py"]
    A --> X["Claude: distrito, giro<br/>y requisitos"]
    X --> R["RAG de normas<br/>ai/rag.py"]
    X --> M["Medidas publicadas<br/>ai/medidas.py"]
    R --> E["Claude evalúa y cita<br/>ai/analisis.py"]
    M --> E
    E --> V["Verifica citas<br/>ai/citas.py"]
    E --> S["Regla del rojo, sin IA<br/>ai/semaforo.py"]
    V --> P["Semáforo"]
    S --> P
```

Detalle en [docs/arquitectura.md](docs/arquitectura.md).

| Pieza | Qué usa | Dónde corre | Por qué |
|---|---|---|---|
| Búsqueda de normas | intfloat/multilingual-e5-small + ChromaDB (`ai/rag.py`) | En el servidor | 468 fragmentos de 5 normas; el índice va precalculado en el repo. |
| Medidas parecidas | El mismo modelo e5-small (`ai/medidas.py`) | En el servidor | Por cada requisito elige 5 medidas del distrito y 3 de otras municipalidades, de las 530 publicadas. |
| Comprensión y evaluación | Claude Opus 5.5 con salidas estructuradas y Pydantic (`ai/llm.py`, `ai/prompts.py`) | API de Anthropic | Entiende cómo habla el emprendedor y devuelve un esquema validado. El texto se anonimiza antes de enviarse. |
| Semáforo rojo | Regla en Python, sin IA (`ai/semaforo.py`, `ai/textos.py`) | En el servidor | Una decisión legal no se deja a un modelo. |
| Hosting | Streamlit Community Cloud | — | Gratis. El Dockerfile queda en el repo por si se migra. |

### Cómo correrlo en local

```bash
conda create -n tupa python=3.12 -y
conda activate tupa
pip install -r requirements.txt
cp .env.example .env        # y pega tu ANTHROPIC_API_KEY en .env
streamlit run app/app.py
```

Pruebas (no usan la API de Claude):

```bash
python -m tests.test_semaforo   # regla del semáforo rojo
python -m tests.test_normas     # división de las normas por artículo
python -m tests.test_analisis   # flujo completo con Claude simulado
python -m tests.test_app        # la app con un caso escrito y Claude simulado (~1 min)
python -m tests.test_citas      # cómo se arma cada cita de la base legal
python -m ai.rag buscar "me piden croquis de ubicación"   # prueba del buscador
```

Cifras de la sección 2:

```bash
python -m scripts.hallazgos
```

### Fuentes de datos

| Fuente | Rango | Para qué |
|---|---|---|
| Normas exportadas del SPIJ (`data/normas/`): D.Leg. 1256 (con la Ley 32587), TUO de la Ley 27444 (DS 006-2026-JUS), TUO de la Ley Marco de Licencia de Funcionamiento (DS 163-2020-PCM), D.Leg. 1246, Ley 31866 | Vigentes al 10/11/2026 | Corpus del buscador: 468 fragmentos |
| Scraper del Diario Oficial El Peruano (INDECOPI, municipalidades) | 01/01/2025 – 10/11/2026 | Semáforo rojo |
| [Listado de INDECOPI de resoluciones con efectos generales](https://www.gob.pe/institucion/indecopi/informes-publicaciones/4292797-listado-de-resoluciones-con-efectos-generales_barreras-burocraticas) | 2017 – 06/11/2026 | Semáforo rojo (complementa al scraper) |

Cómo se combinan las dos fuentes: [data/publicaciones/LEEME.md](data/publicaciones/LEEME.md). Todo es información pública; no hay datos personales.

### Estructura del repo

```
app/                 # interfaz en Streamlit
ai/                  # prompts, esquemas, buscador, citas, semáforo y la llamada a Claude
scraper/             # Diario Oficial El Peruano, listado de INDECOPI y revisión manual
data/normas/         # textos legales (SPIJ) y su índice de búsqueda
data/publicaciones/  # inaplicaciones con efectos generales publicadas en el Diario Oficial El Peruano
docs/                # arquitectura y capturas
scripts/             # cálculo de las cifras de la sección 2
tests/               # pruebas
```

## 7. Uso de IA en este proyecto


| Parte | Qué hizo Claude Code | Qué se decidió sin IA |
|---|---|---|
| Estructura | Carpetas, configuración y el esqueleto del README, a partir de un brief de diseño | El problema, el alcance (Lima Metropolitana, licencia de funcionamiento) y las reglas de privacidad |
| Datos (`scraper/`) | Scraper del Diario Oficial El Peruano, carga del listado de INDECOPI, Excel de revisión y carga final validada | Revisión manual de las medidas: efectos generales, distrito y cuáles se usan en la app |
| Normas y buscador | Lectura de las normas por artículo con el texto vigente; embeddings y ChromaDB | La elección de las 5 normas y la decisión de mantener los textos modificatorios |
| Claude | La llamada a la API con anonimización, los prompts y la verificación de citas | Los criterios para relacionar un requisito con una medida publicada |
| Semáforo | La regla del rojo en código y sus pruebas | La regla de colores y los textos fijos |
| Citas | Nombre completo de cada norma, numeral y literal | El formato de cita |
| App | Interfaz, límites de consultas y mensajes de error | Cómo se presenta la base legal |
| Despliegue y seguridad | Publicación en Streamlit y revisión del historial (ninguna clave en el repo) | Usar el plan gratuito, poner tope de gasto y cargar las claves manualmente |

---

# English version

A tool for public use that lets entrepreneurs know whether what their municipality asks of them to obtain an operating license is allowed by law, and whether INDECOPI has declared it an unlawful bureaucratic barrier with general effects.

App: https://tupa-bajo-la-lupa.streamlit.app/ · License: [MIT](LICENSE)

## 1. The problem

Entrepreneurs constantly face bureaucratic hurdles when obtaining an operating license to start their businesses, but few know that there is an entire legal regime aimed at preventing public entities from requiring certain documents. This regime comprises a set of laws (e.g., the General Administrative Procedure Law, Legislative Decree 1246 on administrative simplification, and the Framework Law on Operating Licenses) and even an adjudicating body devoted exclusively to reviewing these requirements and ordering that they not be applied when it finds them unlawful and/or unreasonable.

Legislative Decree 1256, the Law on the Prevention and Elimination of Bureaucratic Barriers, empowers INDECOPI to declare a requirement unlawful when the entity lacks the authority to impose it, when it was not adopted through the legally established procedure, or when it contravenes a higher-ranking rule. INDECOPI can also declare it unreasonable when it is arbitrary or disproportionate.

When INDECOPI declares a requirement unlawful or unreasonable with general effects, the order not to apply it extends to everyone, and the requirement can no longer be enforced from the day after INDECOPI's decision is published in the official gazette, Diario Oficial El Peruano.

Against this background, the problem is clear. The information is scattered across the legal framework in force and the publications of the Diario Oficial El Peruano. The gazette is publicly accessible, but a ruling that declares a bureaucratic barrier is easily lost among all the regulations published every day. There is no simple way to answer the question "can they ask me for this in my district?".

As a result, many entrepreneurs keep complying with, or paying for, requirements that have already been declared barriers.

## 2. The intervention

In this context, the tool TUPA bajo la lupa ("TUPA under the magnifying glass") was developed. "TUPA" stands for Texto Único de Procedimientos Administrativos (Single Text of Administrative Procedures), the document in which every public entity, including municipalities, must list its procedures and the requirements for each one. The name refers precisely to taking a close look at what is being required of entrepreneurs.

The tool is a free web application where entrepreneurs describe, in their own words, their district, their business, and what the municipality is asking of them to obtain the operating license. The tool identifies each requirement and checks it against two sources: (i) the laws that regulate what may be required, and (ii) a database of the measures that INDECOPI declared bureaucratic barriers with general effects, built from the rulings published in the Diario Oficial El Peruano.

To build this demo, information was collected on the rulings in which INDECOPI declared bureaucratic barriers imposed by municipalities, published between 2017 and November 10, 2026, from the search engine of the Diario Oficial El Peruano and INDECOPI's list of rulings with general effects. Since a single ruling may declare several barriers, the information was broken down by measure: 530 measures contained in 222 rulings. Each measure was then reviewed to determine whether it has general effects, which municipality it applies to, and whether it is still in force. As a result, 396 measures were linked to the Metropolitan Municipality of Lima and 36 district municipalities; the remaining 134, from outside Metropolitan Lima, are kept only as precedents. Finally, the Lima measures were classified by type of requirement using keywords (technical or operational conditions, documents, location or activity bans, deadlines, opening hours, and fees).

When an entrepreneur submits a query, the tool sends the text to the API of Claude, Anthropic's language model, which identifies the district, the line of business, and each requirement. For each requirement, a search engine retrieves the relevant articles of the applicable laws and the most similar measures in the rulings database. With that information, Claude assesses the requirement and cites the applicable law, and the code checks that the citation appears word for word in the article; if it does not, it is not shown. The red light, however, is not decided by the AI but by a fixed rule: it is assigned only when the requirement matches a measure from the same district that has general effects, is still in force, and is already effective, that is, from the day after its publication in the Diario Oficial El Peruano.

As a result of each query, the entrepreneur receives a traffic light for each requirement:

- 🔴 Red: INDECOPI declared that measure a bureaucratic barrier with general effects for their district, and the declaration is already in effect. The app shows INDECOPI's ruling and article 8 of Legislative Decree 1256.
- 🟡 Amber: there are INDECOPI rulings on other districts, or laws that could support its unlawfulness. They are shown with their legal basis.
- 🟢 Green: the law allows it to be required.

![The traffic light with INDECOPI's ruling](docs/capturas/2_semaforo.png)

## 3. Safeguards

- The legal decision is not made by the AI. A red light only appears when there is a published ruling with general effects for that district, still in force and already effective.
- Verifiable citations. The system checks that every citation appears word for word in the law.
- Privacy. Before the text is sent to Claude, ID numbers (DNI), tax IDs (RUC), phone numbers and emails are replaced.
- Limited use. Each visitor can make up to 5 queries, there is a cap of 60 per day, and the API account has a spending limit.
- Guidance, not legal advice. Complex cases should be reviewed by a lawyer.

## 4. Limitations

- Updates. The data is current as of November 10, 2026.
- Scope. The demo only covers operating licenses in Metropolitan Lima. Measures from outside Lima serve only as precedents.
- Amber is not a conclusion. It signals that the case is worth reviewing.
- No evaluation yet. There is no real-world usage data or impact evaluation.
- Enforcement. Even with a red light, the municipality may keep requiring the measure, and the person has to enforce the ruling on their own.

## 5. Policy implications and next steps

- Open data. A structured, searchable registry of the measures with general effects, by municipality and type of requirement and linked to their publication in the Diario Oficial El Peruano, would solve part of the problem. This project shows that it is feasible.
- Bringing the information to the moment of the procedure. INDECOPI or the municipalities themselves could offer the tool at the service counter or in the digital TUPA.
- Measuring compliance. Cross-checking current TUPAs against the declared measures would make it possible to detect which municipalities keep requiring them.

## 6. How it works

```mermaid
flowchart LR
    U["Entrepreneur's text"] --> A["Anonymizes<br/>ai/llm.py"]
    A --> X["Claude: district, business<br/>and requirements"]
    X --> R["RAG over the laws<br/>ai/rag.py"]
    X --> M["Published measures<br/>ai/medidas.py"]
    R --> E["Claude assesses and cites<br/>ai/analisis.py"]
    M --> E
    E --> V["Checks citations<br/>ai/citas.py"]
    E --> S["Red-light rule, no AI<br/>ai/semaforo.py"]
    V --> P["Traffic light"]
    S --> P
```

Details (in Spanish) in [docs/arquitectura.md](docs/arquitectura.md).

| Component | What it uses | Where it runs | Why |
|---|---|---|---|
| Legal search | intfloat/multilingual-e5-small + ChromaDB (`ai/rag.py`) | On the server | 468 fragments from 5 laws; the index is precomputed in the repo. |
| Similar measures | The same e5-small model (`ai/medidas.py`) | On the server | For each requirement, it picks 5 measures from the district and 3 from other municipalities, out of the 530 published. |
| Understanding and assessment | Claude Opus 5.5 with structured outputs and Pydantic (`ai/llm.py`, `ai/prompts.py`) | Anthropic API | Understands how entrepreneurs talk and returns a validated schema. The text is anonymized before it is sent. |
| Red light | Python rule, no AI (`ai/semaforo.py`, `ai/textos.py`) | On the server | A legal decision is not left to a model. |
| Hosting | Streamlit Community Cloud | — | Free. The Dockerfile stays in the repo in case of a migration. |

### Running it locally

```bash
conda create -n tupa python=3.12 -y
conda activate tupa
pip install -r requirements.txt
cp .env.example .env        # and paste your ANTHROPIC_API_KEY into .env
streamlit run app/app.py
```

Tests (they do not use the Claude API):

```bash
python -m tests.test_semaforo   # red-light rule
python -m tests.test_normas     # splitting the laws by article
python -m tests.test_analisis   # full flow with a simulated Claude
python -m tests.test_app        # the app with a written case and a simulated Claude (~1 min)
python -m tests.test_citas      # how each legal citation is built
python -m ai.rag buscar "me piden croquis de ubicación"   # search test (queries are in Spanish)
```

Figures in section 2:

```bash
python -m scripts.hallazgos
```

### Data sources

| Source | Period | Purpose |
|---|---|---|
| Laws exported from SPIJ, Peru's official legal information system (`data/normas/`): Legislative Decree 1256 (with Law 32587), Single Ordered Text (TUO) of Law 27444 (Supreme Decree 006-2026-JUS), TUO of the Framework Law on Operating Licenses (Supreme Decree 163-2020-PCM), Legislative Decree 1246, Law 31866 | In force as of Nov 10, 2026 | Search corpus: 468 fragments |
| Scraper of the Diario Oficial El Peruano (INDECOPI, municipalities) | Jan 1, 2025 – Nov 10, 2026 | Red light |
| [INDECOPI's list of rulings with general effects](https://www.gob.pe/institucion/indecopi/informes-publicaciones/4292797-listado-de-resoluciones-con-efectos-generales_barreras-burocraticas) | 2017 – Nov 6, 2026 | Red light (complements the scraper) |

How the two sources are combined (in Spanish): [data/publicaciones/LEEME.md](data/publicaciones/LEEME.md). All information is public; there is no personal data.

### Repository structure

```
app/                 # Streamlit interface
ai/                  # prompts, schemas, search, citations, traffic light and the call to Claude
scraper/             # Diario Oficial El Peruano, INDECOPI's list and manual review
data/normas/         # legal texts (SPIJ) and their search index
data/publicaciones/  # non-application orders with general effects published in the Diario Oficial El Peruano
docs/                # architecture and screenshots
scripts/             # calculation of the figures in section 2
tests/               # tests
```

## 7. Use of AI in this project

| Part | What Claude Code did | What was decided without AI |
|---|---|---|
| Structure | Folders, configuration and the README skeleton, based on a design brief | The problem, the scope (Metropolitan Lima, operating licenses) and the privacy rules |
| Data (`scraper/`) | Scraper of the Diario Oficial El Peruano, loading of INDECOPI's list, review spreadsheet and final validated load | Manual review of the measures: general effects, district, and which ones the app uses |
| Laws and search | Reading the laws article by article with the text in force; embeddings and ChromaDB | The choice of the 5 laws and the decision to keep the amending texts |
| Claude | The API call with anonymization, the prompts and the citation check | The criteria for linking a requirement to a published measure |
| Traffic light | The red-light rule in code and its tests | The color rules and the fixed texts |
| Citations | Full name of each law, numeral and letter | The citation format |
| App | Interface, query limits and error messages | How the legal basis is presented |
| Deployment and security | Publishing on Streamlit and reviewing the history (no keys in the repo) | Using the free plan, setting a spending cap and loading the keys manually |


