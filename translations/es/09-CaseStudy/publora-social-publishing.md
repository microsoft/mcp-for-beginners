# Estudio de Caso: Publicar en Redes Sociales desde un Agente con un Servidor MCP Remoto

> **Aviso:** Varios servicios y proyectos de código abierto pueden publicar en redes sociales, y un equipo también podría integrar directamente la API de cada red. El escenario a continuación se presenta como un ejemplo trabajado de cómo se puede diseñar y consumir un **servidor MCP remoto con capacidad de escritura**. Publora es un servicio comercial con un nivel gratuito; los patrones descritos aquí se aplican a cualquier servidor MCP que realice acciones irreversibles en nombre de un usuario.

## Visión general

Esta lección está dirigida a [la especificación MCP del 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermedio. **Tiempo:** 20–40 minutos, sin incluir la configuración de la cuenta.
Completa el [caso de documentación](./docs-mcp/README.md) y revisa
[seguridad](../02-Security/README.md). Este es un ejercicio en papel; no
requiere una cuenta de Publora ni acceso a una red social.

Una herramienta *con capacidad de escritura* modifica datos o realiza una acción externa. Un borrador
no es lo mismo que un control de aprobación obligatorio. *Idempotencia* significa que repetir
la misma solicitud produce el efecto previsto una sola vez, según un contrato documentado.
OAuth es una forma de que un usuario conceda a una aplicación acceso limitado sin
compartir una contraseña. PKCE (Proof Key for Code Exchange) ayuda a proteger un código de
autorización de OAuth contra la interceptación.

## Objetivos de aprendizaje

- Distinguir un borrador de un límite de aprobación impuesto por el servidor.
- Identificar el comportamiento seguro cuando el resultado de una solicitud de publicación es incierto.

Las capacidades del producto que se indican a continuación se atribuyen al
[README de la revisión baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
La instantánea del código fuente y el servicio alojado difieren. El protocolo alojado, la publicación,
los reintentos y el comportamiento de las pruebas no se han verificado aquí; tampoco
se confirma aquí que ninguna de las versiones sea una implementación de MCP 2026-07-28.

Un agente podría redactar una publicación para varias redes, cada una con su propia API y
reglas para los medios. Una herramienta de publicación puede realizar el siguiente paso, pero una llamada equivocada
puede hacer público el contenido. Este caso se centra en las salvaguardas para esa acción de escritura.

## Escenario

Un pequeño equipo de relaciones con desarrolladores redacta publicaciones dentro de un agente (Claude, VS Code, Cursor — el cliente no importa). Quieren que el agente:

- vea qué cuentas sociales tiene conectadas el equipo,
- redacte una publicación y la mantenga como borrador para que un humano la apruebe,
- adjunte una imagen,
- la programe para varias redes en un momento elegido,
- y luego informe cómo funcionó.

De manera crucial, quieren que el agente *no pueda* publicar accidentalmente mientras aún están experimentando.

## Herramientas Usadas

- [Servidor MCP de Publora](https://github.com/publora/mcp-server) — el proveedor
  documenta un servicio HTTP Streamable alojado con herramientas de publicación, programación,
  contenido multimedia y cuentas. Su README actual indica que las analíticas de LinkedIn
  están disponibles a través de su API REST, **no** mediante MCP alojado. Los listados de registros y
  los nombres de las herramientas no son pruebas de conformidad con el protocolo ni de seguridad de autorización.

## Flujo de trabajo conceptual

La secuencia siguiente describe un flujo de trabajo previsto, no una ejecución
alojada verificada. Comprueba los esquemas y permisos actuales de las herramientas antes de confiar en
cualquier operación. Para esta lección, no conectes una cuenta ni publiques una entrada.

1. **Conecta el servidor.** El proveedor documenta el inicio de sesión en el navegador para los
   clientes OAuth compatibles y las claves API para otros entornos. La ejecución sin interfaz
   no implica inherentemente que OAuth no sea compatible. Verifica las capacidades reales del cliente y
   del servidor; evita incluir credenciales en la configuración confirmada.
2. **Enumera las conexiones.** El agente llama a `list_connections` y recibe las cuentas conectadas con sus identificadores.
3. **Crea un borrador.** El agente llama a `create_post` *sin* una hora programada. La publicación se guarda como borrador: no se publica nada.
4. **Adjunta contenido multimedia.** Las URL públicas de imágenes se pasan en la misma llamada; el servidor las descarga y valida.
5. **Programa.** Después de que una persona lo apruebe, `update_post` establece el estado como programado con una hora ISO 8601.
6. **Mide.** Descubre las herramientas de estadísticas disponibles para tu red.
   El proveedor documenta `post_stats` para las cuentas compatibles de Mastodon y Bluesky;
   consulta la documentación de la API REST para las analíticas de LinkedIn en lugar de asumir
   que la antigua herramienta MCP `linkedin_post_stats` aún existe en el servicio alojado.

## Ejemplo de Prompt

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Diagrama de Flujo Mermaid

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## Implementación Técnica

Las siguientes lecciones son requisitos de diseño que deben evaluarse en una
integración con capacidad de escritura, no afirmaciones de que se haya verificado el comportamiento de un proveedor sin ejecutarlo.

### Descubrimiento abierto, ejecución autenticada

Una implementación puede hacer públicos los esquemas de herramientas y exigir autorización
para ejecutarlas, o proteger ambas cosas. No des por sentado que Publora permite
el uso anónimo de `tools/list`: la instantánea publicada del código fuente comprueba una clave de API antes de gestionar
solicitudes MCP
([fuente](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

Para una implementación del protocolo actual, usa metadatos por solicitud y
`server/discover`, no un protocolo de enlace `initialize`. Para operaciones protegidas por OAuth,
sigue los requisitos de la especificación actual sobre el desafío `401`, los metadatos de recursos protegidos
y el descubrimiento del servidor de autorización. El descubrimiento abierto es una decisión de
implementación, no un permiso para invocar una herramienta.

### Registro: registro dinámico del cliente, y qué lo reemplaza

El proveedor documenta el inicio de sesión OAuth del navegador, pero aquí no se han verificado los metadatos alojados, PKCE,
el comportamiento de los tokens de actualización ni los mecanismos de registro.
Inspeccione los metadatos reales del recurso protegido y el servidor de autorización asociado
antes de seleccionar un flujo de registro.

El registro dinámico de clientes (DCR) permite que un cliente se registre en un servidor
de autorización. En MCP 2026-07-28, considéralo un comportamiento de compatibilidad obsoleto.
La alternativa recomendada es un documento de metadatos del cliente (CIMD): el cliente
aloja sus metadatos en una URL HTTPS que se usa como su `client_id`. También se admite
el prerregistro. Los clientes validan el emisor de la respuesta de autorización, usan PKCE
y solicitan tokens para el recurso previsto. Comprueba el servidor real antes de
dar por sentado que admite CIMD.

### Las anotaciones de herramientas no son decoración

Para tu implementación, asigna a las herramientas títulos útiles e indicaciones pertinentes:
`readOnlyHint`, `destructiveHint`, `idempotentHint` y `openWorldHint`.

Los clientes pueden usar estas sugerencias al presentar opciones de confirmación. Son
sugerencias no confiables, no son mecanismos de autorización ni de exigencia de aprobación; un servidor debe hacer cumplir
sus propias reglas. Consulta los requisitos de revisión actuales del directorio de cada conector
en lugar de asumir una política universal.

### Hacer que los identificadores no se puedan inventar

Copia los identificadores de plataforma de `list_connections` en lugar de adivinarlos.
En tu servidor, valida esos identificadores y su titularidad antes de modificar
o publicar una publicación. Aquí no se ha verificado el comportamiento de rechazo del proveedor.

Rechaza los identificadores desconocidos o no autorizados en lugar de actuar basándote en un valor supuesto.

### Fallar antes de publicar, con un mensaje accionable

Algunas redes requieren contenido multimedia. Valide los requisitos específicos de cada plataforma antes de
programar y devuelva un error que identifique el requisito faltante.

Por ejemplo, «Instagram requiere contenido multimedia: adjunta una imagen o un video» es más
útil que un error genérico `400`.

### Hacer que los reintentos sean seguros

No asumas que `create_post` o `update_post` aceptan o hacen cumplir una
clave de idempotencia: su comportamiento alojado no se verificó. Descubre los
esquemas actuales y lee el contrato de reintentos del proveedor. Si un tiempo de espera deja
incierto el resultado de una publicación, inspecciona la publicación existente antes de reintentar en lugar de crear
otra.

Para un servidor que usted controla, acepte una clave de idempotencia, vincúlela a quien realiza la llamada y a la
solicitud, rechace los usos conflictivos y reproduzca el resultado registrado en los reintentos idénticos.
Pruebe las solicitudes duplicadas y simultáneas con un proveedor de publicación inyectado
antes de confiar en esa garantía.

### Proveer una forma de probar que no publica nada

Usa un entorno aislado documentado por el proveedor o un publicador inyectado al probar
rutas de escritura. Una cadena de destino inventada no es un límite de seguridad; no des por sentado que
impide la publicación.

Para un servidor que controlas, aísla las credenciales y los destinos de prueba de
producción, prueba la aprobación y el manejo de solicitudes duplicadas, y comprueba que el
publicador no haya recibido ninguna solicitud de una cuenta real. No ejecutes pruebas de mutación solo
para descubrir si existe una operación nula no documentada.

## Practica y comprueba

Usando el escenario anterior, redacta una propuesta de tres pasos: muestra el borrador y
el destino a una persona, registra la aprobación y, luego, programa el contenido aprobado.
Ahora supongamos que la llamada de programación agota el tiempo de espera. No envíes una segunda escritura a ciegas:
primero inspecciona la publicación existente y el contrato de reintentos del proveedor. Un prompt
por sí solo no hace cumplir la aprobación; una capa de políticas o credenciales separadas deben
hacerla cumplir.

Si falla una solicitud de descubrimiento de solo lectura, consulta la documentación de autenticación y
protocolo del proveedor. No pruebes los permisos publicando en una cuenta real.
Si no hay un entorno de pruebas documentado, mantén este ejercicio en teoría.

## Resumen

- El paso de publicación pasó del navegador a la misma conversación en la que se escribe el contenido, y el hábito de empezar con un borrador mantiene a una persona al tanto. Hay que ser precisos respecto a lo que eso significa: un borrador es una convención, no un límite. Las mismas credenciales pueden programar o publicar, así que quien necesite un control de aprobación real debe aplicarlo fuera de la herramienta: con credenciales separadas o una capa de políticas delante del servidor.
- Las diferencias entre redes —requisitos de medios, hilos, controles de respuesta— se gestionan una sola vez en el servidor, en lugar de en cada agente que se comunica con él.
- El proveedor documenta varias integraciones de cliente. Se debe comprobar
  de forma independiente si una integración específica admite el descubrimiento
  del protocolo actual o CIMD; ninguno de los dos se verificó aquí.

## Referencias

- [Servidor MCP de Publora (código fuente)](https://github.com/publora/mcp-server)
- [Documentación de la API y MCP de Publora](https://docs.publora.com)
- [Entrada del registro MCP: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [Especificación de MCP — Autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Especificación de MCP — Herramientas y anotaciones](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Qué Sigue

- Caso opcional anterior: [API Management](./apimsample.md)
- Volver a: [Vista general de casos prácticos](./README.md)
- Después de los casos: [Temas avanzados](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->