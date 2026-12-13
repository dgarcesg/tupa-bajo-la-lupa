# Arquitectura de TUPA bajo la lupa

```mermaid
flowchart TD
    U["Emprendedor: escribe su caso<br/>app/app.py"] --> A["Anonimiza DNI, RUC, teléfonos y correos<br/>ai/llm.py"]
    A --> X["Claude Opus 5.5: distrito, giro y requisitos<br/>salida estructurada · ai/prompts.py"]
    X --> R["Buscador de normas (RAG)<br/>e5-small + ChromaDB · ai/rag.py"]
    X --> M["Medidas publicadas más parecidas<br/>e5-small · ai/medidas.py"]
    R --> E["Claude Opus 5.5: evalúa cada requisito y cita la norma<br/>ai/analisis.py"]
    M --> E
    E --> V["Comprueba cada cita palabra por palabra<br/>ai/citas.py"]
    E --> S["Regla del rojo, sin IA: art. 8.3 del D.Leg. 1256<br/>ai/semaforo.py + textos fijos ai/textos.py"]
    V --> P["Semáforo por requisito con su base legal"]
    S --> P

    subgraph DATOS["Datos públicos (se preparan antes, sin IA)"]
        N["SPIJ: 5 normas<br/>data/normas/"]
        EP["Scraper del Diario Oficial El Peruano<br/>scraper/elperuano.py"]
        LI["Listado de INDECOPI con efectos generales<br/>scraper/listado_indecopi.py"]
        RF["Revisión manual<br/>publicaciones_para_revisar.csv"]
    end
    N --> R
    EP --> RF
    LI --> RF
    RF --> M
    RF --> S
```

## Cómo leerlo

1. **Extracción.** La persona escribe su caso en una casilla de texto. Antes de enviar el texto a Claude, el código reemplaza DNI, RUC, teléfonos y correos. Claude devuelve, en un esquema fijo (Pydantic), el distrito, el giro y la lista de requisitos.
2. **Búsqueda.** Para cada requisito, el buscador trae los artículos más parecidos de las 5 normas (468 fragmentos) y las medidas publicadas más parecidas: 5 del distrito de la persona y 3 de otras municipalidades.
3. **Evaluación.** Claude evalúa cada requisito, solo como ámbar o verde, citando la norma y copiando la frase exacta. El código comprueba que esa frase esté palabra por palabra en el artículo citado; si no está, la cita no se muestra.
4. **Rojo.** El rojo no lo decide la IA. Sale solo si el requisito coincide con una medida de **ese distrito** que INDECOPI declaró barrera burocrática **con efectos generales**, publicada en el Diario Oficial El Peruano y vigente, y desde el día siguiente de su publicación (art. 8.3 del D.Leg. 1256). Los textos del rojo y de los precedentes son fijos y no los escribe la IA.
