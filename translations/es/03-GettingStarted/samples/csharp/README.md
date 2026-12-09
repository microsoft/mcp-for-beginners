# Servicio MCP de calculadora básica

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) con el SDK oficial de C# 2.4.1.

Este servicio ofrece operaciones básicas de calculadora a través del Protocolo de contexto de modelo (MCP). Está diseñado como un ejemplo sencillo para principiantes que están aprendiendo sobre implementaciones de MCP.

Para obtener más información, consulta [SDK de C#](https://github.com/modelcontextprotocol/csharp-sdk)

## Lo que aprenderás

Conectar un host a una calculadora local e inspeccionar el resultado de una herramienta.

## Requisitos previos y pruebas automatizadas

Usa el [SDK de .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Desde una clonación completa del repositorio, sigue [las instrucciones de prueba de .NET](../../tests/dotnet/README.md) para compilar el ejemplo y ejecutar pruebas unitarias aritméticas y una prueba de humo estricta de `2026-07-28` stdio.
Revisa la [lección del primer servidor](../../01-first-server/README.md).

El SDK gestiona la detección, los metadatos por solicitud y los envoltorios de resultados. La prueba de humo llama a todas las herramientas y verifica que la división por cero devuelva un error de herramienta.

## Características

Este servicio de calculadora ofrece las siguientes capacidades:

1. **Operaciones aritméticas básicas**:
   - Suma de dos números
   - Resta de un número de otro
   - Multiplicación de dos números
   - División de un número por otro (con comprobación de división por cero)

## Configuración

Para una nueva sesión de Copilot, sigue la [lección de VS Code](../../04-vscode/README.md)
para agregar un servidor **Command (stdio)**. Usa `dotnet run --project` seguido de
la ruta absoluta a `03-GettingStarted/samples/csharp/src/calculator.csproj`
en tu copia de trabajo. Pon la ruta entre comillas si contiene espacios.

La siguiente configuración gestionada por el editor es para el obsoleto
entorno Local. Su solicitud de entrada no se puede reenviar a Copilot. Consulta la
[referencia de configuración](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
antes de reutilizarla.

1. **Configurar un servidor MCP heredado**:
   - Abre tu espacio de trabajo en VS Code.
   - Crea un archivo `.vscode/mcp.json` en la carpeta de tu espacio de trabajo para configurar servidores MCP. Ejemplo de configuración:

     ```jsonc
     {
       "inputs": [
         {
           "type": "promptString",
           "id": "repository-root",
           "description": "The absolute path to the repository root"
         }
       ],
       "servers": {
         "calculator-mcp-dotnet": {
           "type": "stdio",
           "command": "dotnet",
           "args": [
             "run",
             "--project",
             "${input:repository-root}/03-GettingStarted/samples/csharp/src/calculator.csproj"
           ]
         }
       }
     }
     ```

   - Se te pedirá que introduzcas la raíz del repositorio de GitHub, que se puede obtener con el comando `git rev-parse --show-toplevel`.

## Uso del servicio

El servicio expone los siguientes endpoints de API a través del protocolo MCP:

- `add(numberA, numberB)`: Sumar dos números
- `subtract(numberA, numberB)`: Restar el segundo número del primero
- `multiply(numberA, numberB)`: Multiplicar dos números
- `divide(numberA, numberB)`: Dividir el primer número por el segundo (con comprobación de división por cero)
- `is_prime(number)`: Comprobar si un número es primo

## Probar con GitHub Copilot Chat en VS Code

1. Prueba a enviar una solicitud al servicio mediante el protocolo MCP. Por ejemplo, puedes preguntar:
   - "Suma 5 y 3"
   - "Resta 10 de 4"
   - "Multiplica 6 y 7"
   - "Divide 8 entre 2"
   - "¿37854 es primo?"
2. Selecciona las herramientas del servidor de calculadora configurado en Copilot. Revisa los
   detalles de la llamada a la herramienta y el resultado para confirmar que se ejecutó.


## Versión en contenedor

La solución anterior es excelente si tienes instalado el SDK de .NET y todas las dependencias están disponibles. Sin embargo, si quieres compartir la solución o ejecutarla en un entorno diferente, puedes usar la versión en contenedor.

1. Inicia Docker y asegúrate de que esté en ejecución.
1. Desde una terminal, navega hasta la carpeta `03-GettingStarted\samples\csharp\src` 
1. Para compilar una imagen local de Docker para el servicio de calculadora, ejecuta:
   ```bash
   docker build -t mcp-calculator .
   ``` 

Publicar una imagen es opcional y requiere un registro y los permisos adecuados.
El ejemplo local no requiere una carga.

## Usar la versión en Docker con la configuración heredada

El siguiente ejemplo de `servers` y `envFile` está gestionado por el editor y no es una
configuración nativa de Copilot. Para una nueva sesión de Copilot, agrega el comando
`docker run --rm -i mcp-calculator` mediante **MCP: Add Server**.

1. En el archivo `.vscode/mcp.json`, reemplaza la configuración del servidor por la siguiente:
   ```json
    {
      "servers": {
        "mcp-calculator": {
          "command": "docker",
          "args": [
            "run",
            "--rm",
            "-i",
            "mcp-calculator"
          ],
          "envFile": "",
          "env": {}
        }
      }
    }
   ```
   La opción `--rm` elimina el contenedor al detenerse, y `-i` mantiene
   la entrada estándar abierta para los mensajes MCP. El último argumento es la imagen local.

## Probar la versión en Docker

En la configuración heredada gestionada por el editor, inicia el servidor mediante su
acción **Start**. En una sesión de Copilot, usa el comando configurado.
Luego pide a la calculadora que realice una operación e inspecciona el resultado de la herramienta.

## Solución de problemas

Si el servidor no se inicia, comprueba la ruta del proyecto y el SDK de .NET seleccionado.
Para la opción del contenedor, verifica que Docker esté en ejecución y que la imagen local
se haya compilado correctamente.

## Comprueba lo que has aprendido

¿Por qué el comando de Docker usa `-i`? Mantiene abierta la entrada estándar para los
mensajes MCP.

## Resumen

La calculadora local expone herramientas aritméticas y de comprobación de números primos mediante stdio.

## Qué sigue

Continúa con [tu primer cliente](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->