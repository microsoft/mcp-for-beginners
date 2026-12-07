# Cliente LLM de calculadora

> [!NOTE]
> Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Usa LangChain4j 1.24.1 y Spring Boot 4.1.2. El cliente selecciona explícitamente
> `2026-07-28`, por lo que nunca recurre silenciosamente a un protocolo de enlace heredado.
> Inicia el servidor del capítulo 1 con el transporte `MODERN` de Spring AI 2.1.0.

Una aplicación Java que demuestra cómo usar LangChain4j para conectarse a un servicio de calculadora MCP (Model Context Protocol) mediante la API compatible con OpenAI de MiniMax.
Un LLM es un modelo de lenguaje grande. Una definición de herramienta le indica al modelo qué
operaciones están disponibles y qué argumentos aceptan.

## Lo que aprenderás

Conectar un modelo a un servidor de calculadora e inspeccionar sus respuestas.

## Requisitos previos

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (o usa el wrapper de Maven incluido)
- Una clave de API de MiniMax
- El [servidor de calculadora](../../../01-first-server/solution/java/README.md)
  en ejecución en `http://127.0.0.1:8080/mcp`

Ejecuta los comandos desde este directorio. Las solicitudes al proveedor pueden generar cargos.
Los ejemplos de indicaciones y las definiciones de herramientas se envían a MiniMax; usa
ejemplos no sensibles si los cambias.

Para cada llamada a una herramienta sugerida por el modelo, revisa el nombre y los argumentos que se muestran.
Escribe `y` para aprobarla; cualquier otra respuesta, o ejecutar sin una consola
interactiva, deniega la llamada. Aprobarla no garantiza que una herramienta sea segura.

## Obtener una clave de API

Esta aplicación usa la API compatible con OpenAI de MiniMax. Sigue estos pasos para obtener tu clave y endpoint:

### 1. Elegir un endpoint
1. Usa `https://api.minimax.io/v1` para el endpoint global
2. Usa `https://api.minimaxi.com/v1` para el endpoint de China

### 2. Crear una clave de API
1. Crea una clave de API de MiniMax desde tu cuenta de MiniMax
2. Guarda la clave en un lugar seguro

### 3. Configurar las variables de entorno

#### En Windows (Símbolo del sistema):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### En Windows (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### En macOS/Linux:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## Configuración e instalación

1. **Clona o ve al directorio del proyecto**

2. **Instala las dependencias**:
   ```cmd
   mvnw clean install
   ```
   En macOS/Linux:
   ```bash
   ./mvnw clean install
   ```
   O si tienes Maven instalado globalmente:
   ```cmd
   mvn clean install
   ```

3. **Configura las variables de entorno** (consulta la sección «Obtener una clave de API» más arriba)

4. **Inicia el servicio de calculadora MCP**:
   Inicia el servidor de calculadora enlazado antes que el cliente. Su endpoint Streamable HTTP
   es `http://127.0.0.1:8080/mcp`.

## Ejecutar la aplicación

En Windows:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

En macOS/Linux:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## Qué hace la aplicación

La aplicación demuestra tres interacciones principales con el servicio de calculadora:

1. **Suma**: Calcula la suma de 24.5 y 17.3
2. **Raíz cuadrada**: Calcula la raíz cuadrada de 144
3. **Ayuda**: Muestra las funciones de calculadora disponibles

## Salida esperada

Si se ejecuta correctamente, deberías ver una salida similar a esta:
La formulación del modelo y las herramientas elegidas pueden variar.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Solución de problemas

### Problemas comunes

1. **«La variable de entorno OPENAI_API_KEY no está configurada»**
   - Configura `OPENAI_API_KEY` en la misma terminal desde la que ejecutas la aplicación.
   - Si abres una terminal nueva, vuelve a configurarla antes de ejecutar la aplicación.

2. **Conexión rechazada a `127.0.0.1:8080`**
   - Asegúrate de que el servicio de calculadora MCP se esté ejecutando en el puerto 8080
   - Comprueba si otro servicio está usando el puerto 8080

3. **«Error de autenticación»**
   - Verifica que tu clave de API sea válida
   - Comprueba que `OPENAI_BASE_URL` coincida con el endpoint que querías usar

4. **Errores de compilación de Maven**
   - Asegúrate de usar Java 25 LTS: `java -version`
   - Prueba a limpiar la compilación: `mvnw clean`

### Depuración

Para habilitar el registro de depuración, añade el siguiente argumento de JVM al ejecutar:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Los registros pueden contener datos de solicitudes; usa ejemplos no sensibles y revísalos
antes de compartirlos.

## Configuración

La aplicación está configurada para:

- Usar `MiniMax-M3.1-Flash` de forma predeterminada; configura `MINIMAX_MODEL_ID=MiniMax-M3` para el
  otro modelo actual
- Conservar los valores de `MINIMAX_MODEL_ID` heredados o personalizados configurados explícitamente;
  la disponibilidad depende de tu endpoint
- Conectarse a `OPENAI_BASE_URL` cuando esté configurado; de lo contrario, usar `https://api.minimaxi.com/v1` cuando `MINIMAX_REGION=cn_zh`, o `https://api.minimax.io/v1` de forma predeterminada
- Conectarse al servicio MCP en `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- Usar un tiempo de espera de 60 segundos para las solicitudes

## Dependencias

Dependencias clave que se usan en este proyecto:
- **LangChain4j**: Para la integración de IA y la gestión de herramientas
- **LangChain4j MCP**: Para la compatibilidad con Model Context Protocol
- **LangChain4j OpenAI official**: Para la integración con la API compatible con OpenAI de MiniMax
- **Spring Boot**: Para el framework de la aplicación y la inyección de dependencias

## Probar sin credenciales de servicios en la nube

Ejecuta `mvn clean verify` para ejecutar las pruebas de solicitudes al modelo con mocks locales,
además de una prueba de fixture MCP del protocolo actual que ejercita la fábrica de clientes
de producción. No se realizan solicitudes a MiniMax ni a Azure. Las llamadas en vivo al modelo requieren tus
propias credenciales y no quedan demostradas por la suite sin conexión.

## Licencia

Consulta la [licencia](../../../../../../LICENSE) del repositorio para obtener más información.

## Comprueba lo que has aprendido

¿La prueba sin conexión demuestra que tus credenciales del proveedor funcionan? No. Las llamadas en vivo
requieren tus propias credenciales y una implementación disponible.

## Resumen

El cliente conecta un modelo con las herramientas de calculadora expuestas por el servidor MCP.

## Qué sigue

Continúa con [usar un servidor en VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->