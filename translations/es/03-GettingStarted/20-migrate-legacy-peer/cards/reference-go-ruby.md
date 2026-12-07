# Notas de referencia de Go y Ruby

> Esta lección tiene como objetivo [Especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Estas son notas de referencia, no un itinerario. El curso no tiene una
solución de Go ni de Ruby, así que no hay nada aquí que ejecutar contra la transcripción compartida. Cada
nota responde a una pregunta que suele plantearse un equipo de migración, con un enlace a la
versión que la responde.

> [!NOTE]
> **NO VERIFICADO:** No se instaló ni ejecutó Go ni Ruby para este laboratorio. Cada
> afirmación a continuación es una cita o paráfrasis del código fuente etiquetado y de las notas de la versión a las que enlaza.
> a las que enlaza.

## Go 1.9.0: HTTP con estado negocia silenciosamente una versión inferior

El SDK de Go 1.9.0 es una versión de correcciones y refuerzo. Sus
[notas de la versión](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
dicen que «no añade ninguna revisión nueva del protocolo: `2026-07-28` sigue siendo la versión más reciente
que negocia el SDK». El soporte para 2026-07-28 llegó en
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
y esa versión indica qué ajuste hay que comprobar:

> El transporte HTTP streamable acepta solicitudes en la versión de protocolo
> `2026-07-28` solo cuando `StreamableHTTPOptions.Stateless = true`Si quieres
> exponer el nuevo protocolo por HTTP, configura `Stateless = true`; si quieres
> mantener sesiones con estado, tus clientes negociarán una versión inferior hasta `2025-11-25`.

El campo es `Stateless bool` en `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 en v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
Su comentario lo vincula con MCP sin estado
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). En
el modo sin estado, el controlador acepta solo `POST`, y `GET` y `DELETE` obtienen
`405 Method Not Allowed` (L157, L414-423).

**Por qué es importante para este laboratorio.** Un servidor Go con estado no falla con un
cliente. Responde, y el cliente termina en 2025-11-25. Python SDK 2.3.0 incluso
tiene un comentario para este caso: un servidor que responde `server/discover` pero
no anuncia ninguna versión moderna («el valor predeterminado de streamable con estado de go-sdk hace
esto») obtiene la `initialize` alternativa de reserva (`mcp/client/_probe.py` L104-111). Esa es
la degradación silenciosa que detecta la `require_modern()` protección de este laboratorio. Si
migras un servidor HTTP de Go, configura `Stateless = true` y comprueba una traza, no solo
la compilación.

## Ruby 1.13.0: un bus de suscripciones para más de un proceso

El SDK de Ruby
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
añade un bus de suscripciones conectable
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). El
problema que resuelve es de escalabilidad: un `subscriptions/listen` flujo vive en
el proceso que lo aceptó, por lo que un cambio publicado por otro trabajador o
réplica nunca llegaba a él. El PR lo llama «la última pieza restante de
estado entre procesos en el ciclo de vida moderno».

- Pasa un bus al transporte HTTP Streamable con el `subscription_bus:`
  argumento de palabra clave
  ([`streamable_http_transport.rb` L262 en v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Debe responder a `publish` y `subscribe`, o el transporte lanza
  `ArgumentError` (L380-382).
- El valor predeterminado `MCP::Server::SubscriptionBus` está en el proceso
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- La [guía de suscripciones](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  presenta un bus respaldado por Redis. El SDK no incluye ningún adaptador de intermediario.

**Compáralo con Python.** La
[lección de suscripciones](../../19-subscriptions/README.md) usa el
`InMemorySubscriptionBus` de Python y señala que las réplicas detrás de un equilibrador de carga necesitan
un `SubscriptionBus` respaldado por un servicio compartido de publicación-suscripción. El PR de Ruby
dice que porta la misma interfaz que el de Python `SubscriptionBus` y TypeScript
`ServerEventBus`. La pregunta de diseño es la misma en los tres: qué
proceso mantiene el flujo y cómo llega hasta él un cambio realizado en otro lugar?

## Los niveles no son promesas de funciones

En la [lista de SDK](https://modelcontextprotocol.io/docs/sdk), Go y Ruby son
ambos de nivel 1. La [página de niveles de SDK](https://modelcontextprotocol.io/community/sdk-tiers)
dice que las extensiones de protocolo como Tasks «no son obligatorias para ningún nivel». Consulta
las notas de cada versión para la función que necesitas.

Vuelve a la [descripción general de la lección](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->