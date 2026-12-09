# Ejemplo: Host Básico

Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Un host de referencia local que se conecta a los servidores MCP actuales y muestra
las interfaces de herramientas mediante un entorno aislado de iframe de origen independiente. No es una frontera de
seguridad de producción para aplicaciones arbitrarias que no sean de confianza.

Este host básico también puede usarse para probar Apps MCP durante el desarrollo local.

## Qué aprenderás

Conecta el host a un servidor de aplicaciones local y examina cómo renderiza la interfaz de usuario de una herramienta.

## Requisitos previos

Usa Node.js 26.14.0 LTS y un navegador. Comienza con un clon completo del repositorio y
revisa la [lección sobre MCP Apps](../../../README.md).

## Archivos Clave

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - Host de React
  para la selección de herramientas, los parámetros y la gestión de iframes.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - Proxy de iframe
  externo con validación y retransmisión bidireccional de mensajes.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - Conexión al servidor,
  llamada a herramientas y configuración de AppBridge.

## Comenzando

Ejecuta `npm test` para la comprobación de regresión del tema con Vitest 4, y
`npm run build` para comprobar los tipos y empaquetar ambas páginas host.
Primero compila e inicia el [servidor de la aplicación](../../../code/typescript/README.md).
Luego, desde este directorio, inicia el host:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

De forma predeterminada, el host se conecta a `http://127.0.0.1:3001/mcp` mediante el descubrimiento
`2026-07-28` con anclaje, sin SSE ni alternativa heredada. Ambos puertos del host,
8080 y 8081, deben estar libres. Los servidores se enlazan solo a `127.0.0.1` y rechazan
hosts y orígenes no incluidos en la lista. Configura distintos endpoints MCP con un array
JSON en `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

En el navegador, selecciona el servidor y la herramienta `get-time`, luego selecciona **Llamar a la
herramienta**. Inspecciona la marca de tiempo devuelta y la interfaz renderizada; la marca de tiempo
varía.

## Arquitectura

Este ejemplo utiliza un patrón de sandbox con doble iframe para aislar la interfaz de usuario:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**¿Por qué dos iframes?**

- El iframe externo se ejecuta en un origen independiente (puerto 8081), lo que impide el acceso
  directo al host.
- El iframe interno recibe HTML mediante `srcdoc` y está restringido por los atributos
  de sandbox.
- Los mensajes pasan por el iframe externo, que los valida y retransmite.

La separación de origen y las restricciones del entorno aislado reducen el acceso al DOM del host.
Revise la validación de mensajes, la CSP, los dominios de recursos permitidos, la autorización,
y la configuración de implementación antes de confiar en el contenido de aplicaciones externas.

## Solución de problemas

Si el host no puede conectarse, comprueba que el servidor de la aplicación esté en funcionamiento en
`http://127.0.0.1:3001/mcp` y que los puertos 8080 y 8081 estén libres.
Si no aparece la interfaz, inspecciona el resultado de la herramienta y vuelve a compilar la interfaz de usuario del servidor
de la aplicación.

## Comprueba tu comprensión

¿Las restricciones de iframe reemplazan la revisión de los controles de seguridad de una aplicación? No.
Revise también la validación de mensajes, los permisos y la configuración de implementación.

## Resumen

El host se conecta a un servidor MCP y renderiza el recurso de aplicación vinculado.

## Qué sigue

Volver a la [lección de MCP Apps](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->