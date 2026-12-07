# Ingeniería del contexto en el ecosistema MCP

Esta lección está dirigida a [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Los ejemplos ejecutables de contexto usan Python **3.13.17** y el SDK oficial
`mcp` **2.3.0**, fijado en [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avanzado · Duración estimada: 60–120 minutos**, sin contar la configuración, las descargas
ni el aprovisionamiento en la nube. Completa el [Módulo 09](../../09-CaseStudy/README.md)
y la [lección sobre contexto explícito](../mcp-root-contexts/README.md).
La tokenización divide el texto en unidades que procesa un modelo; los tokens no siempre
corresponden uno a uno con las palabras.

MCP no conserva implícitamente una conversación ni inicializa una sesión de protocolo.
Pasa el contexto seleccionado en los argumentos de herramientas o en los URI de recursos, y usa
identificadores autorizados, emitidos por el servidor, para el estado de la aplicación entre llamadas. La
[lección sobre contexto explícito](../mcp-root-contexts/README.md) muestra alternativas
a Roots, ya obsoleto. Los registros operativos se envían a stderr o a
OpenTelemetry, en lugar de usar la capacidad de registro del protocolo, ya obsoleta.

## Descripción general

La ingeniería del contexto es un concepto emergente en el ámbito de la IA que explora cómo se estructura, se entrega y se mantiene la información durante las interacciones entre clientes y servicios de IA. A medida que evoluciona el ecosistema del Model Context Protocol (MCP), entender cómo gestionar eficazmente el contexto se vuelve cada vez más importante. Este módulo presenta el concepto de ingeniería del contexto y explora sus posibles aplicaciones en implementaciones de MCP.

## Objetivos de aprendizaje

Al final de este módulo, podrás:

- Entender el concepto emergente de ingeniería del contexto y su posible función en las aplicaciones de MCP
- Identificar los desafíos clave de la gestión del contexto que aborda el diseño del protocolo MCP
- Explorar técnicas para mejorar el rendimiento de los modelos mediante una gestión más eficaz del contexto
- Considerar métodos para medir y evaluar la eficacia del contexto
- Aplicar estos conceptos emergentes para mejorar las experiencias de IA mediante el marco MCP

## Introducción a la ingeniería del contexto

La ingeniería del contexto es un concepto emergente centrado en el diseño y la gestión deliberados del flujo de información entre usuarios, aplicaciones y modelos de IA. A diferencia de campos consolidados como la ingeniería de prompts, la ingeniería del contexto todavía está siendo definida por quienes la practican mientras trabajan para resolver los desafíos específicos de proporcionar a los modelos de IA la información adecuada en el momento oportuno.

A medida que han evolucionado los modelos de lenguaje grandes (LLM), la importancia del contexto se ha hecho cada vez más evidente. La calidad, la pertinencia y la estructura del contexto que proporcionamos afectan directamente los resultados del modelo. La ingeniería del contexto explora esta relación y busca desarrollar principios para gestionar el contexto eficazmente.

> «En 2025, los modelos disponibles son extremadamente inteligentes. Pero ni siquiera la persona más inteligente podrá hacer su trabajo eficazmente sin el contexto de lo que se le pide que haga... La “ingeniería del contexto” es el siguiente nivel de la ingeniería de prompts. Se trata de hacerlo automáticamente en un sistema dinámico». — Walden Yan, Cognition AI

La ingeniería del contexto podría abarcar:

1. **Selección del contexto**: determinar qué información es pertinente para una tarea determinada
2. **Estructuración del contexto**: organizar la información para maximizar la comprensión del modelo
3. **Entrega del contexto**: optimizar cómo y cuándo se envía la información a los modelos
4. **Mantenimiento del contexto**: gestionar el estado y la evolución del contexto a lo largo del tiempo
5. **Evaluación del contexto**: medir y mejorar la eficacia del contexto

Estas áreas de interés son especialmente pertinentes para el ecosistema MCP, que proporciona una forma estandarizada para que las aplicaciones proporcionen contexto a los LLM.


## La perspectiva del recorrido del contexto

Una forma de visualizar la ingeniería del contexto es seguir el recorrido de la información a través de un sistema MCP:

```mermaid
graph LR
    A[User Input] --> B[Context Assembly]
    B --> C[Model Processing]
    C --> D[Response Generation]
    D --> E[State Management]
    E -->|Next Interaction| A
    
    style A fill:#A8D5BA,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#7FB3D5,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#C39BD3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

### Etapas clave del recorrido del contexto:

1. **Entrada del usuario**: información sin procesar del usuario (texto, imágenes, documentos)
2. **Ensamblaje del contexto**: combinación de la entrada del usuario con el contexto del sistema, el historial de la conversación y otra información recuperada
3. **Procesamiento del modelo**: el modelo de IA procesa el contexto ensamblado
4. **Generación de la respuesta**: el modelo produce resultados basados en el contexto proporcionado
5. **Gestión del estado**: el sistema actualiza su estado interno según la interacción

Esta perspectiva destaca la naturaleza dinámica del contexto en los sistemas de IA y plantea preguntas importantes sobre la mejor manera de gestionar la información en cada etapa.

## Principios emergentes de la ingeniería del contexto

A medida que toma forma el campo de la ingeniería del contexto, quienes la practican empiezan a definir algunos principios iniciales. Estos principios pueden ayudar a orientar las decisiones de implementación de MCP:

### Principio 1: compartir contexto pertinente y autorizado

Mantén las pruebas necesarias para tomar una decisión coherentes entre los componentes
autorizados para tomarla. No compartas historiales completos, credenciales
ni documentos privados solo para evitar la fragmentación. Selecciona las pruebas pertinentes,
conserva su procedencia y aplica los permisos de cada destinatario.

```mermaid
graph TD
    subgraph "Fragmented Context Approach"
    A1[Agent 1] --- C1[Context 1]
    A2[Agent 2] --- C2[Context 2]
    A3[Agent 3] --- C3[Context 3]
    end
    
    subgraph "Unified Context Approach"
    B1[Agent] --- D1[Authorized shared evidence]
    end
    
    style A1 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A2 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A3 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B1 fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C1 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C2 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C3 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D1 fill:#D7BDE2,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

En las aplicaciones MCP, pasa paquetes explícitos de pruebas a través de límites
autorizados. La coherencia no anula el principio de privilegio mínimo.

### Principio 2: reconocer que las acciones conllevan decisiones implícitas

Cada acción que realiza un modelo incorpora decisiones implícitas sobre cómo interpretar el contexto. Cuando varios componentes actúan sobre contextos distintos, estas decisiones implícitas pueden entrar en conflicto y producir resultados incoherentes.

Este principio tiene implicaciones importantes para las aplicaciones MCP:
- Prioriza el procesamiento lineal de tareas complejas frente a la ejecución paralela con contexto fragmentado
- Proporciona a cada punto de decisión la información pertinente que está autorizado a leer
- Conserva las decisiones anteriores y los identificadores de origen sin reenviar secretos

### Principio 3: equilibrar la profundidad del contexto con las limitaciones de la ventana

A medida que las conversaciones y los procesos se alargan, las ventanas de contexto acaban desbordándose. La ingeniería eficaz del contexto explora métodos para gestionar esta tensión entre un contexto exhaustivo y las limitaciones técnicas.

Entre los posibles métodos que se están explorando se incluyen:
- La compresión del contexto que conserva la información esencial y reduce el uso de tokens
- La carga progresiva del contexto según su pertinencia para las necesidades actuales
- El resumen de interacciones anteriores conservando las decisiones y los datos clave

## Desafíos del contexto y diseño del protocolo MCP

El Model Context Protocol (MCP) se diseñó teniendo en cuenta los desafíos específicos de la gestión del contexto. Entender estos desafíos ayuda a explicar aspectos clave del diseño del protocolo MCP:


### Desafío 1: limitaciones de la ventana de contexto
La mayoría de los modelos de IA tienen ventanas de contexto de tamaño fijo, lo que limita la cantidad de información que pueden procesar a la vez.

**Respuesta del diseño de MCP:** 
- El protocolo admite contexto estructurado basado en recursos que se pueden referenciar eficazmente
- Los recursos se pueden paginar y cargar progresivamente

### Desafío 2: determinación de la pertinencia
Es difícil determinar qué información es más pertinente incluir en el contexto.

**Respuesta del diseño de MCP:**
- Las herramientas flexibles permiten recuperar información dinámicamente según las necesidades
- Los prompts estructurados permiten organizar el contexto de forma coherente

### Desafío 3: persistencia del contexto
La gestión del estado entre interacciones requiere un seguimiento cuidadoso del contexto.

**Respuesta del diseño de MCP:**
- No hay una sesión de protocolo ni un historial de conversación implícitos
- El estado explícito de la aplicación se pasa como argumentos o identificadores autorizados
- Reautorización, caducidad y revocación al resolver un identificador almacenado

### Desafío 4: contexto multimodal
Los distintos tipos de datos (texto, imágenes, datos estructurados) requieren un tratamiento diferente.

**Respuesta del diseño de MCP:**
- El diseño del protocolo admite varios tipos de contenido
- Representación estandarizada de la información multimodal

### Desafío 5: seguridad y privacidad
El contexto suele contener información confidencial que debe protegerse.

**Respuesta del diseño de MCP:**
- Límites claros entre las responsabilidades del cliente y del servidor
- Opciones de procesamiento local para minimizar la exposición de datos

Entender estos desafíos y cómo los aborda MCP proporciona una base para explorar técnicas más avanzadas de ingeniería del contexto.

## Enfoques emergentes de ingeniería del contexto

A medida que se desarrolla el campo de la ingeniería del contexto, van surgiendo varios enfoques prometedores. Estos reflejan el pensamiento actual, no prácticas recomendadas consolidadas, y probablemente evolucionarán a medida que adquiramos más experiencia con las implementaciones de MCP.

### 1. Procesamiento lineal de un solo hilo

En contraste con las arquitecturas multiagente que distribuyen el contexto, algunas personas que trabajan en este campo están descubriendo que el procesamiento lineal de un solo hilo produce resultados más coherentes. Esto coincide con el principio de mantener un contexto unificado.
El siguiente diagrama muestra una tarea que pasa por tres pasos de procesamiento
secuenciales antes de producir un resultado.

```mermaid
graph TD
    A[Task Start] --> B[Process Step 1]
    B --> C[Process Step 2]
    C --> D[Process Step 3]
    D --> E[Result]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

El procesamiento lineal permite que cada paso reciba los resultados anteriores. Que
sea más fiable o eficiente que el procesamiento paralelo depende de la tarea;
compara ambos enfoques con el mismo conjunto de evaluación.

### 2. Fragmentación y priorización del contexto

Dividir contextos extensos en fragmentos manejables y priorizar lo más importante.

Empieza con el [servidor de contexto](../../../../05-AdvancedTopics/samples/advanced_server.py) ejecutable y el
[cliente](../../../../05-AdvancedTopics/samples/advanced_client.py). El servidor expone un catálogo de elementos permitidos
y una plantilla de recursos de documentos; el cliente selecciona un documento y
pasa un identificador explícito entre llamadas a herramientas. El conjunto de prueba no implementa la fragmentación, la clasificación ni la generación.

Para un corpus más grande, autoriza los documentos antes de clasificarlos, divídelos en
fragmentos acotados, ordénalos según la consulta y conserva los identificadores de origen al
ensamblar el contexto seleccionado. Mide la recuperación y el uso de tokens con un
conjunto de evaluación fijo. Esto es lógica de recuperación de la aplicación, no una
capacidad de MCP. Comparte solo contexto pertinente y autorizado, no todos los
documentos disponibles.

Desde `05-AdvancedTopics`, ejecuta el ejemplo:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

El conjunto de prueba usa documentos locales públicos; no consulta un índice de recuperación
activo ni evalúa los resultados del modelo. Para evaluar esos aspectos por separado, configura los
proveedores y compara los resultados con un conjunto de datos de evaluación.

Comprueba que el resultado incluya las entradas del catálogo `security` y `weather`, seguidas
por el documento meteorológico seleccionado y un resumen para principiantes. El identificador de contexto
hace referencia al estado almacenado en el servidor; no es una credencial ni una sesión de protocolo.
Si el cliente no puede importar `mcp`, activa el entorno desde la
[configuración del módulo](../README.md#run-and-validate) y vuelve a ejecutarlo.

Prueba esta comprobación: si la pregunta trata sobre el tiempo, ¿qué conjunto de prueba deberías
seleccionar y deberías enviar el catálogo completo como contexto privado? Selecciona
`weather` y envía solo información pertinente y autorizada. El catálogo es
sintético; seleccionarlo no demuestra la calidad de un sistema de recuperación activo.

### 3. Carga progresiva del contexto

Cargar el contexto progresivamente, según sea necesario, en lugar de hacerlo todo a la vez.
En el siguiente diagrama, una aplicación envía una solicitud inicial, el servidor
consulta al modelo con un contexto mínimo y, si es necesario, añade contexto antes
de devolver una respuesta final al usuario.

```mermaid
sequenceDiagram
    participant User
    participant App
    participant MCP Server
    participant AI Model

    User->>App: Ask Question
    App->>MCP Server: Initial Request
    MCP Server->>AI Model: Minimal Context
    AI Model->>MCP Server: Initial Response
    
    alt Needs More Context
        MCP Server->>MCP Server: Identify Missing Context
        MCP Server->>MCP Server: Load Additional Context
        MCP Server->>AI Model: Enhanced Context
        AI Model->>MCP Server: Final Response
    end
    
    MCP Server->>App: Response
    App->>User: Answer
```

La carga progresiva del contexto empieza con un contexto mínimo y lo amplía solo cuando es necesario. Esto puede reducir considerablemente el uso de tokens en consultas sencillas, sin perder la capacidad de responder preguntas complejas.

### 4. Compresión y resumen del contexto

Reducir el tamaño del contexto conservando la información esencial.

```mermaid
graph TD
    A[Full Context] --> B[Compression Model]
    B --> C[Compressed Context]
    C --> D[Main Processing Model]
    D --> E[Response]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

La compresión del contexto se centra en:
- Eliminar información redundante
- Resumir contenido extenso
- Extraer datos y detalles clave
- Conservar los elementos fundamentales del contexto
- Optimizar el uso de tokens

Este enfoque puede ser especialmente valioso para mantener conversaciones largas dentro de las ventanas de contexto o para procesar documentos grandes de forma eficiente. Algunas personas que trabajan en este campo usan modelos especializados específicamente para comprimir el contexto y resumir el historial de conversaciones.


## Consideraciones exploratorias sobre la ingeniería del contexto

Al explorar el campo emergente de la ingeniería del contexto, conviene tener presentes varias consideraciones al trabajar con implementaciones de MCP. No son prácticas recomendadas prescriptivas, sino áreas de exploración que pueden aportar mejoras en tu caso de uso específico.

### Considera tus objetivos de contexto

Antes de implementar soluciones complejas de gestión del contexto, define claramente qué intentas conseguir:
- ¿Qué información específica necesita el modelo para tener éxito?
- ¿Qué información es esencial y cuál es complementaria?
- ¿Cuáles son tus limitaciones de rendimiento (latencia, límites de tokens, costes)?

### Explora enfoques de contexto por capas

Algunas personas que trabajan en este campo están obteniendo buenos resultados al organizar el contexto en capas conceptuales:
- **Capa central**: información esencial que el modelo siempre necesita
- **Capa situacional**: contexto específico de la interacción actual
- **Capa de apoyo**: información adicional que puede resultar útil
- **Capa de reserva**: información a la que se accede solo cuando es necesario

### Investiga estrategias de recuperación

La eficacia de tu contexto suele depender de cómo recuperas la información:
Una incrustación es una representación numérica que se usa para comparar la similitud semántica.

- Búsqueda semántica e incrustaciones para encontrar información conceptualmente pertinente
- Búsqueda basada en palabras clave para encontrar datos específicos
- Enfoques híbridos que combinan varios métodos de recuperación
- Filtrado por metadatos para limitar el alcance según categorías, fechas o fuentes

### Experimenta con la coherencia del contexto

La estructura y el flujo del contexto pueden afectar la comprensión del modelo:
- Agrupar la información relacionada
- Usar un formato y una organización coherentes
- Mantener un orden lógico o cronológico cuando corresponda
- Evitar información contradictoria

### Sopesa las ventajas y desventajas de las arquitecturas multiagente

Aunque las arquitecturas multiagente son populares en muchos marcos de IA, presentan desafíos importantes para la gestión del contexto:
- La fragmentación del contexto puede provocar decisiones incoherentes entre agentes
- El procesamiento paralelo puede introducir conflictos difíciles de resolver
- La sobrecarga de comunicación entre agentes puede contrarrestar las mejoras de rendimiento
- Se requiere una gestión compleja del estado para mantener la coherencia

En muchos casos, un enfoque de agente único con una gestión exhaustiva del contexto puede producir resultados más fiables que varios agentes especializados con contextos fragmentados.

### Desarrolla métodos de evaluación

Para mejorar la ingeniería del contexto con el tiempo, considera cómo medirás el éxito:
- Pruebas A/B de distintas estructuras de contexto
- Seguimiento del uso de tokens y los tiempos de respuesta
- Seguimiento de la satisfacción de los usuarios y las tasas de finalización de tareas
- Análisis de cuándo y por qué fallan las estrategias de contexto

Estas consideraciones son áreas de exploración activas en el campo de la ingeniería del contexto. A medida que madure el campo, probablemente surgirán patrones y prácticas más definidos.

## Medición de la eficacia del contexto: un marco en evolución

A medida que la ingeniería del contexto emerge como concepto, quienes la practican empiezan a explorar cómo podríamos medir su eficacia. Todavía no existe un marco establecido, pero se están considerando diversas métricas que podrían orientar el trabajo futuro.

### Posibles dimensiones de medición


#### 1. Consideraciones sobre la eficiencia de entrada

- **Proporción entre contexto y respuesta**: ¿Cuánto contexto se necesita en relación con el tamaño de la respuesta?
- **Utilización de tokens**: ¿Qué porcentaje de los tokens de contexto proporcionados parece influir en la respuesta?
- **Reducción del contexto**: ¿Con qué eficacia podríamos comprimir la información sin procesar?

#### 2. Consideraciones sobre el rendimiento

- **Impacto en la latencia**: ¿Cómo afecta la gestión del contexto al tiempo de respuesta?
- **Economía de tokens**: ¿Estamos optimizando eficazmente el uso de tokens?
- **Precisión de la recuperación**: ¿Qué tan relevante es la información recuperada?
- **Utilización de recursos**: ¿Qué recursos computacionales se necesitan?

#### 3. Consideraciones sobre la calidad

- **Relevancia de la respuesta**: ¿Qué tan bien responde la respuesta a la consulta?
- **Precisión factual**: ¿La gestión del contexto mejora la corrección factual?
- **Coherencia**: ¿Son coherentes las respuestas a consultas similares?
- **Tasa de alucinaciones**: ¿Un mejor contexto reduce las alucinaciones del modelo?

#### 4. Consideraciones sobre la experiencia del usuario

- **Tasa de seguimiento**: ¿Con qué frecuencia necesitan los usuarios aclaraciones?
- **Finalización de tareas**: ¿Los usuarios logran sus objetivos con éxito?
- **Indicadores de satisfacción**: ¿Cómo valoran los usuarios su experiencia?

### Enfoques exploratorios para la medición

Al experimentar con la ingeniería de contexto en implementaciones de MCP, considera estos enfoques exploratorios:

1. **Comparaciones de referencia**: Establece una referencia con enfoques de contexto sencillos antes de probar métodos más sofisticados

2. **Cambios incrementales**: Cambia un aspecto de la gestión del contexto a la vez para aislar sus efectos

3. **Evaluación centrada en el usuario**: Combina métricas cuantitativas con comentarios cualitativos de los usuarios

4. **Análisis de fallos**: Examina los casos en los que las estrategias de contexto no funcionan para identificar posibles mejoras

5. **Evaluación multidimensional**: Considera las compensaciones entre eficiencia, calidad y experiencia del usuario

Este enfoque experimental y multifacético de la medición se alinea con la naturaleza emergente de la ingeniería de contexto.

## Reflexiones finales

La ingeniería de contexto es un área de exploración emergente que podría resultar fundamental para crear aplicaciones MCP eficaces. Si reflexionas detenidamente sobre cómo fluye la información por tu sistema, podrías crear experiencias de IA más eficientes, precisas y valiosas para los usuarios.

Las técnicas y los enfoques descritos en este módulo representan ideas iniciales en este campo, no prácticas consolidadas. La ingeniería de contexto podría convertirse en una disciplina más definida a medida que evolucionen las capacidades de la IA y profundicemos en nuestro conocimiento. Por ahora, la experimentación combinada con una medición cuidadosa parece ser el enfoque más productivo.

## Posibles direcciones futuras

El campo de la ingeniería de contexto aún está en sus primeras etapas, pero están surgiendo varias direcciones prometedoras:

- Los principios de la ingeniería de contexto podrían influir significativamente en el rendimiento de los modelos, la eficiencia, la experiencia del usuario y la fiabilidad
- Los enfoques de un solo hilo con una gestión integral del contexto podrían superar a las arquitecturas multiagente en muchos casos de uso
- Los modelos especializados de compresión del contexto podrían convertirse en componentes estándar de los flujos de trabajo de IA
- La tensión entre la integridad del contexto y las limitaciones de tokens probablemente impulsará la innovación en el manejo del contexto
- A medida que los modelos mejoren su capacidad para comunicarse de forma eficiente y similar a los humanos, la verdadera colaboración multiagente podría ser más viable
- Las implementaciones de MCP podrían evolucionar para estandarizar los patrones de gestión del contexto que surjan de la experimentación actual

El siguiente diagrama ilustra un ciclo: la exploración da lugar a patrones
emergentes, la validación a prácticas consolidadas, la aplicación a nuevos desafíos
y la innovación conduce de nuevo a la exploración.

```mermaid
graph TD
    A[Early Explorations] -->|Experimentation| B[Emerging Patterns]
    B -->|Validation| C[Established Practices]
    C -->|Application| D[New Challenges]
    D -->|Innovation| A
    
    style A fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F4D03F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

## Recursos

### Recursos oficiales de MCP
- [Sitio web del Protocolo de contexto de modelo](https://modelcontextprotocol.io/)
- [Especificación del Protocolo de contexto de modelo](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [Documentación de MCP](https://modelcontextprotocol.io/docs)
- [SDK de C# para MCP](https://github.com/modelcontextprotocol/csharp-sdk)
- [SDK de Python para MCP](https://github.com/modelcontextprotocol/python-sdk)
- [SDK de TypeScript para MCP](https://github.com/modelcontextprotocol/typescript-sdk)
- [Inspector de MCP](https://github.com/modelcontextprotocol/inspector) - Herramienta de prueba visual para servidores MCP

### Artículos sobre ingeniería de contexto
- [No crees sistemas multiagente: principios de la ingeniería de contexto](https://cognition.ai/blog/dont-build-multi-agents) - Ideas de Walden Yan sobre los principios de la ingeniería de contexto
- [Una guía práctica para crear agentes](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - Guía de OpenAI sobre el diseño eficaz de agentes
- [Creación de agentes eficaces](https://www.anthropic.com/engineering/building-effective-agents) - Enfoque de Anthropic para el desarrollo de agentes

### Investigación relacionada
- [Aumento dinámico de recuperación para modelos de lenguaje grandes](https://arxiv.org/abs/2310.01487) - Investigación sobre enfoques de recuperación dinámica
- [Perdidos en el medio: cómo utilizan los modelos de lenguaje los contextos largos](https://arxiv.org/abs/2307.03172) - Investigación importante sobre los patrones de procesamiento del contexto
- [Generación de imágenes jerárquica condicionada por texto con representaciones latentes de CLIP](https://arxiv.org/abs/2204.06125) - Artículo sobre DALL-E 2 con ideas sobre la estructuración del contexto
- [Exploración del papel del contexto en las arquitecturas de modelos de lenguaje grandes](https://aclanthology.org/2023.findings-emnlp.124/) - Investigación reciente sobre el manejo del contexto
- [Colaboración multiagente: una revisión](https://arxiv.org/abs/2304.03442) - Investigación sobre los sistemas multiagente y sus desafíos

### Recursos adicionales
- [Administrar el historial de conversación y las ventanas de contexto](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: selección dinámica de comunidades](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Documentación de Semantic Kernel](https://github.com/microsoft/semantic-kernel)
- [Kit de herramientas de Microsoft Foundry para Visual Studio Code](https://github.com/microsoft/foundry-dev-tools)

## Qué sigue 

**Anterior:** [Integración de agentes de Foundry](../mcp-foundry-agent-integration/README.md) ·
**Siguiente:** [Transporte personalizado de MCP](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->