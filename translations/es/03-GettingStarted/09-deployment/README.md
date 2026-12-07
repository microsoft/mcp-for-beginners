# Implementación de servidores MCP

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermedio. **Estimación de planificación:** 60–120 minutos, sin incluir la configuración
y el aprovisionamiento. **Requisito previo:** [Pruebas](../08-testing/README.md) y la etapa de
seguridad descrita en [la ruta de aprendizaje](../README.md#your-learning-path).

**Recorrido:** [Anterior: Pruebas](../08-testing/README.md) |
[Siguiente: Implementación práctica](../../04-PracticalImplementation/README.md).

Empaqueta un servidor MCP actual antes de elegir una plataforma de alojamiento. Una
simple actualización del paquete no basta: los clientes implementados deben usar un mecanismo moderno de detección y
enviar metadatos de solicitud y encabezados de enrutamiento HTTP en cada llamada.

## Objetivos de aprendizaje

- Elija entre un subproceso local y un servicio de red.
- Empaquete en un contenedor un servidor actual incluido en el repositorio.
- Identifique los controles de autorización y de red necesarios antes de implementar en la nube.

## Subprocesos locales

Un host stdio inicia el servidor por sí mismo. Compila el
[primer servidor de TypeScript](../01-first-server/solution/typescript/README.md)
con Node.js 26.14.0 LTS:
Ejecuta estos comandos desde `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Configure el host para iniciar `node` con la ruta absoluta a `build/index.js`.
Use un host compatible con `2026-07-28`; los clientes personalizados deben fijar esa revisión.
No escriba diagnósticos de inicio en stdout.

## Contenedores HTTP locales

Usa la [calculadora Java](../samples/java/calculator/README.md),
que implementa MCP moderno en lugar de un servidor meteorológico heredado y no relacionado.
Su Dockerfile se compila con Java 25 y Maven 3.9.16.

Desde `03-GettingStarted/samples/java/calculator`, ejecuta:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

La sobrescritura de dirección permite que el servicio reciba tráfico **dentro del contenedor**.
El puerto del host sigue siendo solo accesible desde la interfaz de loopback. No cambies la vinculación del puerto del host a
`0.0.0.0` ni lo publiques en internet: esta calculadora local no es un
servicio remoto autenticado.

Inspector de Connect 2.17.0:

```sh
npx @modelcontextprotocol/inspector@2.17.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

El HTTP Streamable moderno utiliza solicitudes POST autocontenidas, no `/sse`,
`initialize`, IDs de sesión ni un flujo independiente de notificaciones GET. El SDK
establece `MCP-Protocol-Version`, `Mcp-Method` y, para operaciones con nombre,
`Mcp-Name`, de forma coherente con el cuerpo JSON-RPC.

## Implementación en la nube

Los servicios de contenedores, Kubernetes y las plataformas sin servidor adecuadas pueden alojar
el mismo protocolo. Antes de exponer este ejemplo local, implemente y verifique:

1. HTTPS y autorización conforme a los
   [requisitos de autorización actuales](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Políticas exactas de Host y Origin de confianza para el endpoint desplegado.
1. Almacenamiento de secretos, validación de la audiencia del token y autorización en cada operación.
1. Límites de solicitudes, cancelación, tiempos de espera, comprobaciones de estado y registro en stderr o telemetría.
1. Almacenamiento compartido y duradero para identificadores explícitos de aplicación cuando sea necesario, con
   vinculación al llamante, caducidad y autorización por operación.

No uses sesiones de protocolo como identidad ni autorización. Configura el
cliente para el punto de conexión `/mcp` implementado y verifica el descubrimiento, cada
herramienta expuesta, el rechazo del encabezado de enrutamiento y el error de versión no compatible `-32022`.

**Límites de validación:** las pruebas del protocolo Java locales se ejecutan sin recursos en la nube.
La creación de imágenes de Docker, el aprovisionamiento de la plataforma, el ingreso público y la autorización en la nube en tiempo real
todavía deben comprobarse en tu entorno.
Este ejercicio no incluye ninguna implementación en la nube ni la creación de recursos facturables.

## Solución de problemas

Si el contenedor local no puede iniciarse, comprueba la salida de Docker y si el puerto
8080 ya está en uso. Si Inspector no puede conectarse, comprueba que el contenedor
esté en ejecución y que el puerto del host esté vinculado a la interfaz de loopback.

## Comprueba tu comprensión

1. ¿Por qué el ejemplo del contenedor vincula el puerto del host a `127.0.0.1`?
2. ¿Es una sesión del protocolo MCP un mecanismo de autenticación?

El enlace de bucle local limita el acceso desde otros hosts. Las sesiones de protocolo no son
un mecanismo de autenticación; aplica autorización a cada operación.

## Resumen

Ejecute servidores locales con exposición limitada y verifique los controles de transporte y autorización
antes de implementar un servidor para el acceso remoto.

## Recursos adicionales

- [Descripción general de Azure Container Apps](https://learn.microsoft.com/azure/container-apps/overview)
- [Requisitos de transporte de MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Prácticas recomendadas de seguridad de MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Qué sigue

Continúa con [la implementación práctica](../../04-PracticalImplementation/README.md).
Para profundizar opcionalmente, explora [temas avanzados del servidor](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->