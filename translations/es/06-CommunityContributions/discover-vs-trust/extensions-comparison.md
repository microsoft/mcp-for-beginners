# Comparación de habilidades, tarjetas de servidor y eventos

> Esta lección se basa en la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Las habilidades, las tarjetas de servidor y los eventos son extensiones oficiales de MCP. Las tres están
en **Beta**: «Se acepta el uso real. Los cambios incompatibles están documentados». Es fácil
confundir cualquiera de ellas con algo que no es, y ninguna de ellas da permiso
para hacer nada. Esta página explica qué estandariza cada una, cómo funciona su flujo
y qué no demuestra.

Piensa en un hotel. Una habilidad es un procedimiento impreso que el personal de recepción te entrega,
con el sello del mostrador que te lo dio. Una tarjeta de servidor es el letrero de la entrada.
Un evento es el personal de recepción llamando a tu habitación cuando llega un paquete. Leerías
el procedimiento antes de seguirlo, comprobarías que el letrero coincide con la persona del
mostrador y aun así decidirías por tu cuenta si bajas a buscar el paquete.

Las extensiones están desactivadas de forma predeterminada. Un servidor anuncia una extensión en
`server/discover`, y un cliente la usa solo después de habilitarla y ver ese
anuncio. El SDK de Python fijado por este laboratorio, `mcp==2.3.0`, no tiene compatibilidad integrada
con ninguna de las tres: una búsqueda en su código fuente no encuentra `skills/list`,
`skills/get`, `events/list`, `events/poll` ni `server-card`. Por eso, la
única parte ejecutable de esta página es la opción de tarjeta de servidor, que el laboratorio
implementa manualmente.

## De un vistazo

| | Habilidades | Tarjetas de servidor | Eventos |
| --- | --- | --- | --- |
| **Extensión** | `io.modelcontextprotocol/skills` | Tarjeta de servidor MCP, tipo de medio `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Etapa** | Beta, destino aún no indicado | Beta, destino aún no indicado | Beta, destino aún no indicado |
| **Desde cuándo aparece la etiqueta Beta en la descripción general de extensiones** | 2026-10-29 (ese día, la especificación también pasó a `specification/beta/`) | 2026-10-29 | 2026-11-20 (la especificación se añadió en Beta el 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), Final. Abierta el 2026-04-23, fusionada el 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), Final. Abierta el 2026-01-21, fusionada el 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), Final. Abierta el 2026-10-05, fusionada el 2026-11-19. |
| **Qué estandariza** | La publicación de Agent Skills mediante MCP: `skills/list`, `skills/get`, `resources/directory/read` opcional y una entrada de habilidad con metadatos iniciales y un manifiesto de resúmenes de archivos. Los archivos se leen con `resources/read`. | Un documento JSON que describe la identidad y los detalles de conexión de un servidor antes de conectarse a él, que se encuentra mediante un catálogo de IA en `/.well-known/ai-catalog.json` | La suscripción a eventos de sistemas ascendentes con argumentos: `events/list`, seguida de entrega mediante sondeo (`events/poll`), envío (`events/stream`) o webhook (`events/subscribe`) con un cursor reanudable |
| **Quién la proporciona** | Un servidor MCP conectado, a través de tu conexión MCP | El operador del servidor, en un origen HTTP. Un catálogo puede dirigir a tarjetas en otros dominios. | Un servidor MCP conectado que actúa como puente con un sistema ascendente, como el correo o los incidentes |
| **Cuándo la lees** | Después de que `server/discover` anuncie la extensión, cuando el host crea su lista de habilidades o el modelo o el usuario selecciona una habilidad | Antes de conectarte a un servidor HTTP remoto, por ejemplo, para configurar la conexión | Después de que `server/discover` anuncie la extensión, cuando te suscribes y cada vez que llega un evento |
| **Qué no demuestra** | Que la habilidad sea segura o esté escrita por quien crees. Los resúmenes demuestran que el archivo coincide con la entrada, no que ninguno de los dos sea confiable. El nombre de una habilidad no implica autoría ni respaldo. | Nada de carácter autoritativo. Los clientes NO DEBEN tratar el contenido de las tarjetas como autoritativo para tomar decisiones de seguridad o control de acceso. La compatibilidad con extensiones puede variar según el usuario. Una tarjeta no enumera herramientas. | Que la carga útil sea verdadera o segura. Las cargas útiles no son confiables, como los resultados de herramientas. Recibir un evento nunca autoriza al agente a actuar. |
| **No es lo mismo que** | Habilidades de proveedores, como las [habilidades en los agentes de Microsoft Foundry (versión preliminar)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), que creas y versionas dentro de ese producto. Habilidades del sistema de archivos local, que los hosts NO DEBEN permitir que una habilidad servida por MCP imite. Una herramienta, que se ejecuta en el servidor en lugar de dar instrucciones al modelo. | Una entrada de registro `server.json`, que un publicador envía al Registro MCP bajo un espacio de nombres autenticado. `server/discover`, que es activa y por conexión. Un catálogo por usuario de las herramientas que tienes permitido llamar. | `notifications/tools/list_changed` y el resto de la familia `list_changed`, que solo indican que una lista cambió y no llevan argumentos, carga útil ni cursor. `notifications/resources/updated`. Tareas, que registran una operación que el cliente inició por sí mismo. |
| **Compatibilidad en `mcp==2.3.0`** | Ninguna | Ninguna. Este laboratorio obtiene y valida tarjetas con su propio código. | Ninguna |
| **En este laboratorio** | Se compara aquí, no se ejecuta | La [opción Beta](README.md#elective-check-a-server-card-against-serverdiscover) | Se compara aquí, no se ejecuta |

Para ver en paralelo la entrada del registro, la tarjeta de servidor, `server/discover` y `tools/list`,
consulta
[Cuatro formas de conocer un servidor](README.md#four-ways-to-learn-about-a-server).

## Descubrimiento de habilidades vinculado al origen

La identidad de una habilidad es el par formado por la etiqueta que el host asigna al servidor que la proporcionó
y el URI de la habilidad. Dos servidores pueden proporcionar ambos
`skill://refunds/SKILL.md`, y se trata de dos habilidades sin relación entre sí.

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. El servidor declara `resources` y `io.modelcontextprotocol/skills` en
   `server/discover`. Los clientes llaman a `skills/list` y `skills/get` solo después de
   ver esa declaración.
2. `skills/list` devuelve los metadatos iniciales de cada habilidad y un manifiesto completo de
   sus archivos con resúmenes SHA-256 y tamaños. Cuando el host solo tiene un URI,
   `skills/get` devuelve esa única entrada. Un URI desconocido devuelve `-32602`.
3. Cuando el host lee un archivo de la lista, DEBE verificar el tamaño y el resumen, y
   NO DEBE usar contenido que no coincida. También DEBE comparar los metadatos iniciales
   `SKILL.md` con la entrada.
4. Los hosts DEBEN etiquetar el contenido de las habilidades con su servidor de origen en el momento en que
   entra en el contexto del modelo, y DEBEN identificar los servidores con una etiqueta asignada por el host,
   no mediante `serverInfo.name`.
5. Si un host conserva una aprobación, DEBE vincularla a cada `uri` y
   `digest` de la entrada. Un conjunto diferente significa que se revoca la aprobación, y
   el host DEBE volver a preguntar antes de cargar o ejecutar.

El descubrimiento no es un permiso. Los hosts DEBEN tratar el contenido de las habilidades como entrada no confiable
y NO DEBEN tratarlo como una autoridad superior a la de otros contextos. La ejecución de código
en el host y el campo `allowed-tools` requieren aprobación explícita para cada habilidad. La
especificación permite que los hosts exijan aprobación antes de cargar contenido; este laboratorio recomienda
hacerlo y volver a preguntar cada vez que cambie el manifiesto.

La [opción de habilidades](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
prueba cada paso numerado con instantáneas registradas en
`SkillsElectiveTests` en
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
En este laboratorio no hay ningún servidor `skills/list` activo.

## Obtención de tarjetas de servidor públicas

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. Los clientes que realicen descubrimiento a nivel de dominio DEBERÍAN probar
   `/.well-known/ai-catalog.json`.
2. Una entrada de tarjeta de servidor tiene un `identifier`, un `type` de
   `application/mcp-server-card+json` y exactamente uno de `url` o `data`.
3. Un cliente DEBERÍA enviar `Accept: application/mcp-server-card+json` cuando
   obtiene la tarjeta. Un servidor PUEDE alojar su tarjeta en
   `<streamable-http-url>/server-card`.
4. En producción, las tarjetas alojadas DEBEN usar HTTPS. HTTP es solo para el desarrollo local,
   por eso la opción se limita a `127.0.0.1`.
5. Los clientes DEBERÍAN verificar las afirmaciones de una tarjeta con la conexión activa y
   dar preferencia a los valores de ejecución cuando no coincidan. Los clientes NO DEBEN tratar el contenido de la tarjeta
   como autoritativo para tomar decisiones de seguridad o control de acceso.

El descubrimiento no es un permiso. Una tarjeta es una descripción pública y anticipada. No
enumera herramientas, no es específica de cada usuario y la compatibilidad con extensiones se
negocia en `server/discover`.

## Entrega de eventos de sistemas ascendentes

Esta secuencia muestra la entrega mediante sondeo. El envío y los webhooks entregan el mismo
formato de aparición.

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. Un cliente NO DEBE enviar solicitudes `events/*` a un servidor que no haya
   anunciado la extensión.
2. `events/list` describe cada tipo de evento. El cliente se suscribe con un nombre
   y argumentos, y un cursor `null` significa «empezar desde ahora».
3. Cada aparición es `{eventId, name, timestamp, data, cursor}`. El cliente
   guarda el cursor y reanuda desde él.
4. `truncated: true` significa que puede que se hayan omitido eventos. Los clientes DEBERÍAN tratarlo
   como una brecha y guardar el cursor actualizado.
5. Las cargas útiles DEBEN tratarse con la misma cautela que los resultados de herramientas, y
   los clientes DEBERÍAN depurarlas o aislarlas antes de que lleguen a un modelo.

El descubrimiento no es un permiso. Recibir un evento no autoriza al agente a
actuar. Sus llamadas posteriores a herramientas siguen el proceso normal de autorización MCP y, en un
host como el de este laboratorio, pasan por la misma etapa de aprobación de herramientas.

> [!NOTE]
> Estos tres flujos están en Beta y son opcionales. No los necesitas para completar el
> laboratorio. Consulta la [descripción general de extensiones](https://modelcontextprotocol.io/extensions/overview)
> para conocer la etapa actual antes de basarte en cualquiera de ellos.

## Procedencia de las fuentes

Etapas y fechas de las etapas:

- [Descripción general de extensiones](https://modelcontextprotocol.io/extensions/overview),
  la fuente de cada etiqueta de etapa y de la descripción de Beta. Su historial en
  `modelcontextprotocol/modelcontextprotocol` fecha las etiquetas:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, habilidades y tarjetas de
  servidor) y `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, eventos).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  «Mover la especificación de habilidades a specification/beta/ (SEP-3392)»,
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  «Añadir la especificación de la extensión de eventos en Beta», 2026-11-19.
- Las fechas de las solicitudes de incorporación de cambios de SEP provienen de GitHub:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  y [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Flujos y reglas:

- Habilidades:
  [descripción general](https://modelcontextprotocol.io/extensions/skills/overview) y
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (negociación de capacidades L35-67, URI de habilidades L196-205, integridad L476-512,
  consideraciones de seguridad L921-958).
- Tarjetas de servidor:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) y
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (URI well-known L20-31, entradas del catálogo L33-43, flujo del cliente L102-126,
  coherencia L146-179, ubicación alojada L181-200, seguridad del transporte
  L287-290).
- Eventos:
  [descripción general](https://modelcontextprotocol.io/extensions/events/overview) y
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (introducción L11-17, alternativa L78, cursor de sondeo L281, brechas L689,
  cargas útiles no confiables L823-831, autorización L837-843).
- Habilidades de proveedores:
  [Usar habilidades con los agentes de Microsoft Foundry (versión preliminar)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  No está VERIFICADO si esa función puede consumir habilidades proporcionadas por MCP.
- Compatibilidad con el SDK: una búsqueda en el paquete `mcp==2.3.0` instalado de los nombres de métodos
  e identificadores de extensiones anteriores no devolvió coincidencias.

Vuelve al [laboratorio](README.md) o a [Contribuciones de la comunidad](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->