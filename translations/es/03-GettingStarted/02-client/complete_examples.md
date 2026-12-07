# Ejemplos de clientes MCP independientes

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Estos ejemplos independientes complementan el [tutorial de cliente](./README.md).
Elige un lenguaje para ver cómo un cliente descubre un servidor y llama a sus herramientas.
No todos los ejemplos ofrecen las mismas operaciones.

## Lo que aprenderás

Identificar el transporte, iniciar un cliente e inspeccionar los resultados de sus herramientas.

## Requisitos previos

Completa las lecciones del [primer servidor](../01-first-server/README.md) y del
[primer cliente](./README.md). Instala el entorno de ejecución del lenguaje y las
dependencias indicadas para el ejemplo que elijas. Java se conecta a un servidor que ya está
en ejecución; los demás ejemplos inician su servidor mediante la entrada y la
salida estándar (stdio).

## Clientes disponibles

### 1. Cliente Java (`client_example_java.java`)

- **Transporte**: HTTP transmisible
- **Servidor de destino**: `http://127.0.0.1:8080/mcp`
- **Características**:
  - Descubrimiento moderno y capacidades del servidor
  - Listado de herramientas
  - Operaciones de calculadora (sumar, restar, multiplicar, dividir, ayuda)
  - Imprime los resultados de las herramientas

**Para ejecutar:**

El archivo declara `SDKClient` y utiliza la versión oficial y moderna 2.2.0 del SDK de Java.
Inicia el primer servidor Java y luego compila esta copia independiente con Java 25
y Maven 3.9.16 desde este directorio. Este ejemplo de PowerShell utiliza un directorio
temporal de salida sin reemplazar el código fuente de la solución:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Elimina ese directorio temporal específico cuando hayas terminado.
La salida incluye las herramientas disponibles y los resultados de las operaciones
de calculadora y de la herramienta de ayuda.

### 2. Cliente C# (`client_example_csharp.cs`)

- **Transporte**: Stdio (entrada/salida estándar)
- **Servidor de destino**: El primer servidor .NET compilado, iniciado con `dotnet`
- **Características**:
  - Inicio automático del servidor mediante el transporte stdio
  - Listado de herramientas
  - La herramienta `add` (el SDK de C# publica el método `Add` como `add`)
  - Extracción de resultados de texto desde `CallToolResult`

**Para ejecutar:** usa el SDK de .NET 10.0.404. Desde este directorio, compila el servidor
y luego crea un proyecto de consola junto al ejemplo:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

La lista de herramientas y `Add 5 + 3 = Sum 8` aparecen en la salida.
Elige un directorio `csharp-example` nuevo para no sobrescribir archivos existentes.

### 3. Cliente TypeScript (`client_example_typescript.ts`)

- **Transporte**: Stdio (entrada/salida estándar)
- **Servidor de destino**: El servidor TypeScript de `01-first-server/solution/typescript`
- **Características**:
  - Listado de herramientas y la herramienta `add`
  - Listado de plantillas de recursos y lectura de `greeting://World`
  - Listado de prompts y el prompt `review-code`
  - Cierra la conexión para que el proceso termine

**Para ejecutar:** con Node.js 26.14.0, el cliente inicia el servidor con
`node build/index.js`, así que ejecútalo desde el proyecto TypeScript del primer servidor.
Comprueba que `src/client_example_typescript.ts` no exista antes de copiar:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

La salida incluye `Add 5 + 3 = 8`, un recurso de saludo y el prompt de revisión.
La copia permanece en el directorio `src` del proyecto del primer servidor.

### 4. Cliente Python (`client_example_python.py`)

- **Transporte**: Stdio (entrada/salida estándar)  
- **Servidor de destino**: El servidor Python de `01-first-server/solution/python`
- **Características**:
  - Patrón async/await para las operaciones
  - Descubrimiento de herramientas y las herramientas `add` y `subtract`
  - Listado de plantillas de recursos y lectura de `greeting://World`

**Para ejecutar:** desde este directorio, usa CPython 3.13.17 y un entorno virtual
con el SDK MCP de Python instalado. Consulta la
[guía del primer servidor de Python](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

La salida enumera las herramientas, los resultados de la suma y la resta, y un saludo.
La representación exacta de los resultados estructurados depende del SDK.

## Diferencias clave entre implementaciones

| Lenguaje | Transporte | Inicio del servidor | Ejecución | SDK |
| --- | --- | --- | --- | --- |
| Java | HTTP transmisible | Externo | Síncrona | SDK MCP de Java |
| C# | Stdio | Automático | Async/await | SDK MCP de .NET |
| TypeScript | Stdio | Automático | Async/await | SDK MCP de Node |
| Python | Stdio | Automático | AsyncIO | SDK MCP de Python |

## Comprueba lo aprendido

¿Qué ejemplo necesita que se inicie el servidor por separado? El cliente Java; los clientes
stdio inician sus servidores.

## Resumen

Estos clientes muestran el descubrimiento y las llamadas a herramientas mediante HTTP o stdio.

## Qué sigue

Continúa con la [lección sobre clientes LLM](../03-llm-client/README.md).

## Solución de problemas

### Problemas habituales

1. **Conexión rechazada**: Para Java, comprueba el servidor y el punto de conexión.
2. **Módulo no encontrado**: Instala el SDK MCP requerido para tu lenguaje
3. **Permiso denegado**: Comprueba los permisos de archivo para el transporte stdio
4. **Herramienta no encontrada**: Verifica que el servidor implemente las herramientas esperadas

### Consejos para depurar

1. **Activa el registro detallado** en tu SDK MCP
2. **Comprueba los registros del servidor** para ver los mensajes de error
3. **Verifica que los nombres y las firmas de las herramientas** coincidan entre el cliente y el servidor
4. **Prueba primero con MCP Inspector** para validar el funcionamiento del servidor

## Documentación relacionada

- [Tutorial principal de cliente](./README.md)
- [Ejemplos de servidores MCP](../01-first-server/README.md)
- [MCP con integración de LLM](../03-llm-client/README.md)
- [Documentación oficial de MCP](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->