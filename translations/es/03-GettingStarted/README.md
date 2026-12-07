# Primeros pasos

Esta lección se basa en la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Crea tu primer servidor MCP](../../../translated_images/es/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Haz clic en la imagen de arriba para ver el video de esta lección)_

## Tu ruta de aprendizaje

Primero completa [Conceptos básicos](../01-CoreConcepts/README.md). Luego sigue estas
lecciones en orden. Un **servidor** expone herramientas o datos; un **cliente** se conecta
a él. Un modelo de lenguaje grande (LLM) es opcional para las dos primeras lecciones.
Stdio significa entrada y salida estándar: los flujos que un host usa para intercambiar
mensajes con un proceso de servidor local.

1. [Crea tu primer servidor](01-first-server/README.md).
2. [Crea un cliente](02-client/README.md).
3. [Añade un LLM a tu cliente](03-llm-client/README.md).
4. [Usa un servidor en Visual Studio Code](04-vscode/README.md).
5. [Usa el transporte stdio local](05-stdio-server/README.md).
6. [Usa HTTP transmisible](06-http-streaming/README.md).
7. [Inspecciona y depura un servidor](13-mcp-inspector/README.md).

A continuación, estudia [la seguridad de MCP](../02-Security/README.md), luego
[la autenticación simple](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md) y
[la seguridad de Microsoft Entra](../05-AdvancedTopics/mcp-security-entra/README.md).
Vuelve aquí para [las pruebas](08-testing/README.md) y
[la implementación](09-deployment/README.md), y después continúa con
[la implementación práctica](../04-PracticalImplementation/README.md).

### Rutas opcionales

Explora [Microsoft Foundry Toolkit](07-aitk/README.md) u
[otros hosts de MCP](12-mcp-hosts/README.md) cuando puedas ejecutar un servidor local.
Después del recorrido principal, prueba [el uso avanzado del servidor](10-advanced/README.md),
[las solicitudes sin estado y los identificadores explícitos](17-stateless-core/README.md),
[la entrada del usuario en varios intercambios](18-multi-round-trip/README.md) (incluido
el modo URL: pregunta en el navegador sin exponer credenciales),
[las suscripciones y los eventos de cambio](19-subscriptions/README.md),
[migrar un par de noviembre y demostrar qué protocolo se ejecutó](20-migrate-legacy-peer/README.md), o
[MCP Apps](15-mcp-apps/README.md). Estos temas van más allá de la ruta para principiantes.

Se eliminaron las demostraciones independientes de Sampling. Consulta
[dónde se trasladó la lección 3.14](14-sampling/README.md): pregunta a un usuario en 3.18 o llama
directamente a un modelo en 5.6.

**Opcional – se requiere la nube:** [¿Qué es Foundry Toolbox?](16-foundry-toolbox/README.md)
enumera las herramientas de una caja de herramientas de Microsoft Foundry. Requiere Azure (recursos de pago)
y queda fuera del itinerario gratuito para principiantes.

El Model Context Protocol (MCP) es un protocolo abierto que estandariza cómo las aplicaciones proporcionan contexto a los LLM. Piensa en MCP como un puerto USB-C para aplicaciones de IA: ofrece una forma estandarizada de conectar modelos de IA con diferentes fuentes de datos y herramientas.

## Objetivos de aprendizaje

Al final de esta lección, podrás:

- Configurar entornos de desarrollo para MCP en C#, Java, Python, TypeScript y JavaScript
- Crear e implementar servidores MCP básicos con funcionalidades personalizadas (recursos, indicaciones y herramientas)
- Crear aplicaciones host que se conecten a servidores MCP
- Probar y depurar implementaciones de MCP
- Comprender los problemas habituales de configuración y sus soluciones
- Conectar tus implementaciones de MCP a servicios de LLM populares

## Configuración de tu entorno de MCP

Antes de empezar a trabajar con MCP, es importante preparar tu entorno de desarrollo y comprender el flujo de trabajo básico. En esta sección te guiaremos por los pasos iniciales de configuración para que puedas comenzar sin problemas con MCP.

### Requisitos previos

Antes de profundizar en el desarrollo de MCP, asegúrate de tener:

- **Entorno de desarrollo**: para el lenguaje que elijas (C#, Java, Python, TypeScript o JavaScript)
- **IDE/editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm o cualquier editor de código moderno
- **Administradores de paquetes**: NuGet, Maven/Gradle, pip o npm/yarn
- **Claves de API**: solo para ejemplos que llamen a un servicio de IA externo; el primer
  servidor y cliente locales no requieren ninguna. No incluyas las claves en el control de código fuente.


### SDK oficiales

En los próximos capítulos verás soluciones creadas con Python, TypeScript,
Java y .NET. Estos son los SDK oficiales.

La compatibilidad con MCP `2026-07-28` se está implementando de forma independiente en cada lenguaje.
Antes de ejecutar un ejemplo, comprueba la versión del paquete y las notas de la versión del SDK
para consultar las revisiones del protocolo compatibles. Consulta la
[lista oficial de SDK](https://modelcontextprotocol.io/docs/sdk):
- [SDK de C#](https://github.com/modelcontextprotocol/csharp-sdk) - Se mantiene en colaboración con Microsoft
- [SDK de Java](https://github.com/modelcontextprotocol/java-sdk) - Se mantiene en colaboración con Spring AI
- [SDK de TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) - La implementación oficial de TypeScript
- [SDK de Python](https://github.com/modelcontextprotocol/python-sdk) - La implementación oficial de Python (`MCPServer`, llamado `FastMCP` antes de la versión 2.x del SDK)
- [SDK de Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) - La implementación oficial de Kotlin
- [SDK de Swift](https://github.com/modelcontextprotocol/swift-sdk) - Se mantiene en colaboración con Loopwork AI
- [SDK de Rust](https://github.com/modelcontextprotocol/rust-sdk) - La implementación oficial de Rust
- [SDK de Go](https://github.com/modelcontextprotocol/go-sdk) - La implementación oficial de Go

## Comprueba lo que has aprendido

1. ¿Cuál es la diferencia entre un cliente MCP y un servidor MCP?
2. ¿Qué transporte inicia un servidor local como subproceso?
3. ¿Qué deberías estudiar antes de poner un servidor a disposición de otros usuarios?

Un cliente MCP se conecta a un servidor, que expone funcionalidades como herramientas.
El transporte stdio usa un subproceso local. Estudia la etapa de seguridad antes
de poner un servidor a disposición de otras personas.

## Ideas clave

- Configurar un entorno de desarrollo de MCP es sencillo con los SDK específicos de cada lenguaje
- Crear servidores MCP implica crear y registrar herramientas con esquemas claros
- Los clientes MCP se conectan a servidores y modelos para aprovechar capacidades ampliadas
- Las pruebas y la depuración son esenciales para lograr implementaciones de MCP fiables
- Las opciones de implementación abarcan desde el desarrollo local hasta soluciones basadas en la nube

## Practicar

Tenemos un conjunto de ejemplos que complementa los ejercicios que encontrarás en todos los capítulos de esta sección. Además, cada capítulo también tiene sus propios ejercicios y tareas

- [Calculadora en Java](./samples/java/calculator/README.md)
- [Calculadora en .NET](./samples/csharp/README.md)
- [Calculadora en JavaScript](./samples/javascript/README.md)
- [Calculadora en TypeScript](./samples/typescript/README.md)
- [Calculadora en Python](./samples/python/README.md)

## Recursos adicionales

- [Crear agentes con Model Context Protocol en Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Qué sigue

Empieza con la primera lección: [Crear tu primer servidor MCP](01-first-server/README.md)

Después de Inspector, sigue las etapas de seguridad y pruebas de
[tu ruta de aprendizaje](#your-learning-path) antes de continuar con el Módulo 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->