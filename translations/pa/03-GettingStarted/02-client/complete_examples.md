# ਸਟੈਂਡਅਲੋਨ MCP ਕਲਾਇੰਟ ਦੀਆਂ ਉਦਾਹਰਨਾਂ

ਇਹ ਪਾਠ ਇਸ ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਇਹ ਸਟੈਂਡਅਲੋਨ ਉਦਾਹਰਨਾਂ ਇਸ ਦੀ ਪੂਰਕ ਹਨ [ਕਲਾਇੰਟ ਟਿਊਟੋਰਿਅਲ](./README.md).
ਇਹ ਦੇਖਣ ਲਈ ਇੱਕ ਭਾਸ਼ਾ ਚੁਣੋ ਕਿ ਕਲਾਇੰਟ ਸਰਵਰ ਨੂੰ ਕਿਵੇਂ ਲੱਭਦਾ ਹੈ ਅਤੇ ਉਸਦੇ ਟੂਲ ਕਿਵੇਂ ਚਲਾਉਂਦਾ ਹੈ।
ਸਾਰੀਆਂ ਉਦਾਹਰਨਾਂ ਇੱਕੋ ਜਿਹੀਆਂ ਕਾਰਵਾਈਆਂ ਨਹੀਂ ਦਿੰਦੀਆਂ।

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

ਟ੍ਰਾਂਸਪੋਰਟ ਦੀ ਪਛਾਣ ਕਰੋ, ਕਲਾਇੰਟ ਸ਼ੁਰੂ ਕਰੋ ਅਤੇ ਇਸਦੇ ਟੂਲ ਨਤੀਜਿਆਂ ਦੀ ਜਾਂਚ ਕਰੋ।

## ਲੋੜੀਂਦੀਆਂ ਚੀਜ਼ਾਂ

ਪੂਰਾ ਕਰੋ [ਪਹਿਲੇ ਸਰਵਰ ਦੇ](../01-first-server/README.md) ਅਤੇ
[ਪਹਿਲੇ ਕਲਾਇੰਟ ਦੇ](./README.md) ਪਾਠ। ਚੁਣੀ ਹੋਈ ਉਦਾਹਰਨ ਲਈ ਦਿੱਤਾ ਭਾਸ਼ਾ ਰਨਟਾਈਮ ਅਤੇ
ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ। Java ਪਹਿਲਾਂ ਤੋਂ
ਚੱਲ ਰਹੇ ਸਰਵਰ ਨਾਲ ਜੁੜਦਾ ਹੈ; ਬਾਕੀ ਉਦਾਹਰਨਾਂ ਆਪਣਾ ਸਰਵਰ ਸਟੈਂਡਰਡ ਇਨਪੁੱਟ ਅਤੇ
ਆਉਟਪੁੱਟ ਰਾਹੀਂ ਸ਼ੁਰੂ ਕਰਦੀਆਂ ਹਨ (stdio).

## ਉਪਲਬਧ ਕਲਾਇੰਟ

### 1. Java ਕਲਾਇੰਟ (`client_example_java.java`)

- **ਟ੍ਰਾਂਸਪੋਰਟ**: ਸਟ੍ਰੀਮੇਬਲ HTTP
- **ਟਾਰਗੇਟ ਸਰਵਰ**: `http://127.0.0.1:8080/mcp`
- **ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ**:
  - ਆਧੁਨਿਕ ਖੋਜ ਅਤੇ ਸਰਵਰ ਸਮਰੱਥਾਵਾਂ
  - ਟੂਲ ਸੂਚੀ
  - ਕੈਲਕੁਲੇਟਰ ਕਾਰਵਾਈਆਂ (ਜੋੜ, ਘਟਾਓ, ਗੁਣਾ, ਭਾਗ, ਮਦਦ)
  - ਟੂਲ ਦੇ ਨਤੀਜੇ ਦਿਖਾਉਂਦਾ ਹੈ

**ਚਲਾਉਣ ਲਈ:**

ਫ਼ਾਈਲ ਵਿੱਚ ਇਹ ਘੋਸ਼ਿਤ ਹੈ `SDKClient` ਅਤੇ ਅਧਿਕਾਰਤ ਆਧੁਨਿਕ Java SDK 2.2.0 ਵਰਤਦਾ ਹੈ।
Java ਦਾ ਪਹਿਲਾ ਸਰਵਰ ਸ਼ੁਰੂ ਕਰੋ, ਫਿਰ ਇਸ ਸਟੈਂਡਅਲੋਨ ਕਾਪੀ ਨੂੰ Java 25
ਅਤੇ Maven 3.9.16 ਨਾਲ ਇਸ ਡਾਇਰੈਕਟਰੀ ਤੋਂ ਕੰਪਾਇਲ ਕਰੋ। ਇਹ PowerShell ਉਦਾਹਰਨ ਇੱਕ ਅਸਥਾਈ
ਆਉਟਪੁੱਟ ਡਾਇਰੈਕਟਰੀ ਵਰਤਦੀ ਹੈ ਅਤੇ ਹੱਲ ਦੇ ਸਰੋਤ ਨੂੰ ਬਦਲਦੀ ਨਹੀਂ:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

ਮੁਕੰਮਲ ਹੋਣ 'ਤੇ ਸਿਰਫ਼ ਉਹ ਖ਼ਾਸ ਅਸਥਾਈ ਡਾਇਰੈਕਟਰੀ ਹਟਾਓ।
ਆਉਟਪੁੱਟ ਵਿੱਚ ਉਪਲਬਧ ਟੂਲ ਅਤੇ ਕੈਲਕੁਲੇਟਰ
ਕਾਰਵਾਈਆਂ ਅਤੇ ਮਦਦ ਟੂਲ ਦੇ ਨਤੀਜੇ ਸ਼ਾਮਲ ਹਨ।

### 2. C# ਕਲਾਇੰਟ (`client_example_csharp.cs`)

- **ਟ੍ਰਾਂਸਪੋਰਟ**: stdio (ਸਟੈਂਡਰਡ ਇਨਪੁੱਟ/ਆਉਟਪੁੱਟ)
- **ਟਾਰਗੇਟ ਸਰਵਰ**: ਕੰਪਾਇਲ ਕੀਤਾ .NET ਪਹਿਲਾ ਸਰਵਰ, ਜਿਸਨੂੰ ਇਸ ਨਾਲ ਸ਼ੁਰੂ ਕੀਤਾ ਗਿਆ ਹੈ `dotnet`
- **ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ**:
  - stdio ਟ੍ਰਾਂਸਪੋਰਟ ਰਾਹੀਂ ਸਰਵਰ ਆਪਣੇ ਆਪ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ
  - ਟੂਲ ਸੂਚੀ
  - C `add` ਟੂਲ (C ਦਾ# SDK ਵਿਧੀ ਨੂੰ ਪ੍ਰਕਾਸ਼ਿਤ ਕਰਦਾ ਹੈ `Add` ਦੇ ਤੌਰ 'ਤੇ `add`)
  - ਇਸ ਤੋਂ ਟੈਕਸਟ ਨਤੀਜਾ ਕੱਢਣਾ `CallToolResult`

**ਚਲਾਉਣ ਲਈ:** .NET SDK 10.0.404 ਵਰਤੋ। ਇਸ ਡਾਇਰੈਕਟਰੀ ਤੋਂ ਸਰਵਰ ਬਣਾਓ,
ਫਿਰ ਉਦਾਹਰਨ ਦੇ ਨਾਲ ਇੱਕ ਕੰਸੋਲ ਪ੍ਰੋਜੈਕਟ ਬਣਾਓ:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

ਟੂਲ ਸੂਚੀ ਅਤੇ `Add 5 + 3 = Sum 8` ਆਉਟਪੁੱਟ ਵਿੱਚ ਦਿਖਾਈ ਦਿੰਦੇ ਹਨ।
ਇੱਕ ਨਵੀਂ `csharp-example` ਡਾਇਰੈਕਟਰੀ ਚੁਣੋ ਤਾਂ ਜੋ ਮੌਜੂਦਾ ਫ਼ਾਈਲਾਂ ਉੱਤੇ ਲਿਖਿਆ ਨਾ ਜਾਵੇ।

### 3. TypeScript ਕਲਾਇੰਟ (`client_example_typescript.ts`)

- **ਟ੍ਰਾਂਸਪੋਰਟ**: stdio (ਸਟੈਂਡਰਡ ਇਨਪੁੱਟ/ਆਉਟਪੁੱਟ)
- **ਟਾਰਗੇਟ ਸਰਵਰ**: ਇਸ ਤੋਂ TypeScript ਸਰਵਰ `01-first-server/solution/typescript`
- **ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ**:
  - ਟੂਲ ਸੂਚੀ ਅਤੇ `add` ਟੂਲ
  - ਸਰੋਤ ਟੈਂਪਲੇਟਾਂ ਦੀ ਸੂਚੀ ਅਤੇ ਪੜ੍ਹਨਾ `greeting://World`
  - ਪ੍ਰੌੰਪਟ ਸੂਚੀ ਅਤੇ `review-code` ਪ੍ਰੌੰਪਟ
  - ਪ੍ਰਕਿਰਿਆ ਬੰਦ ਕਰਨ ਲਈ ਕਨੈਕਸ਼ਨ ਬੰਦ ਕਰਦਾ ਹੈ

**ਚਲਾਉਣ ਲਈ:** Node.js 26.14.0 ਨਾਲ, ਕਲਾਇੰਟ ਸਰਵਰ ਨੂੰ ਇਸ ਨਾਲ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ
`node build/index.js`ਇਸ ਲਈ ਇਸਨੂੰ ਪਹਿਲੇ-ਸਰਵਰ TypeScript ਪ੍ਰੋਜੈਕਟ ਤੋਂ ਚਲਾਓ।
ਜਾਂਚ ਕਰੋ ਕਿ `src/client_example_typescript.ts` ਕਾਪੀ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਮੌਜੂਦ ਨਾ ਹੋਵੇ:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

ਆਉਟਪੁੱਟ ਵਿੱਚ ਸ਼ਾਮਲ ਹਨ `Add 5 + 3 = 8`ਇੱਕ ਸਵਾਗਤੀ ਸਰੋਤ ਅਤੇ ਸਮੀਖਿਆ ਪ੍ਰੌੰਪਟ।
ਕਾਪੀ ਪਹਿਲੇ-ਸਰਵਰ ਪ੍ਰੋਜੈਕਟ ਦੀ `src` ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਰਹਿੰਦੀ ਹੈ।

### 4. Python ਕਲਾਇੰਟ (`client_example_python.py`)

- **ਟ੍ਰਾਂਸਪੋਰਟ**: stdio (ਸਟੈਂਡਰਡ ਇਨਪੁੱਟ/ਆਉਟਪੁੱਟ)  
- **ਟਾਰਗੇਟ ਸਰਵਰ**: ਇਸ ਤੋਂ Python ਸਰਵਰ `01-first-server/solution/python`
- **ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ**:
  - Async/ਕਾਰਵਾਈਆਂ ਲਈ await ਪੈਟਰਨ
  - ਟੂਲ ਦੀ ਖੋਜ ਅਤੇ `add` ਅਤੇ `subtract` ਟੂਲ
  - ਸਰੋਤ ਟੈਂਪਲੇਟਾਂ ਦੀ ਸੂਚੀ ਅਤੇ ਪੜ੍ਹਨਾ `greeting://World`

**ਚਲਾਉਣ ਲਈ:** ਇਸ ਡਾਇਰੈਕਟਰੀ ਤੋਂ, CPython 3.13.17 ਅਤੇ ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਵਰਤੋ
ਜਿਸ ਵਿੱਚ MCP Python SDK ਇੰਸਟਾਲ ਹੋਵੇ। ਵੇਖੋ
[Python ਪਹਿਲੇ-ਸਰਵਰ ਗਾਈਡ](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

ਆਉਟਪੁੱਟ ਵਿੱਚ ਟੂਲ, ਜੋੜ ਅਤੇ ਘਟਾਓ ਦੇ ਨਤੀਜੇ, ਅਤੇ ਸਵਾਗਤ ਸ਼ਾਮਲ ਹਨ।
ਸੰਰਚਿਤ ਨਤੀਜਿਆਂ ਦੀ ਸਹੀ ਪੇਸ਼ਕਾਰੀ SDK 'ਤੇ ਨਿਰਭਰ ਕਰਦੀ ਹੈ।

## ਲਾਗੂਕਰਨਾਂ ਵਿਚਕਾਰ ਮੁੱਖ ਅੰਤਰ

| ਭਾਸ਼ਾ | ਟ੍ਰਾਂਸਪੋਰਟ | ਸਰਵਰ ਸ਼ੁਰੂ ਕਰਨਾ | ਚਲਾਉਣਾ | SDK |
| --- | --- | --- | --- | --- |
| Java | ਸਟ੍ਰੀਮੇਬਲ HTTP | ਬਾਹਰੀ | ਸਿੰਕ੍ਰੋਨਸ | Java MCP SDK |
| C# | stdio | ਆਟੋਮੈਟਿਕ | Async/await | .NET MCP SDK |
| TypeScript | stdio | ਆਟੋਮੈਟਿਕ | Async/await | Node MCP SDK |
| Python | stdio | ਆਟੋਮੈਟਿਕ | AsyncIO | Python MCP SDK |

## ਆਪਣੀ ਸਮਝ ਦੀ ਜਾਂਚ ਕਰੋ

ਕਿਹੜੀ ਉਦਾਹਰਨ ਲਈ ਸਰਵਰ ਨੂੰ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਸ਼ੁਰੂ ਕਰਨ ਦੀ ਲੋੜ ਹੈ? Java ਕਲਾਇੰਟ; stdio
ਕਲਾਇੰਟ ਆਪਣੇ ਸਰਵਰ ਸ਼ੁਰੂ ਕਰਦੇ ਹਨ।

## ਸਾਰ

ਇਹ ਕਲਾਇੰਟ HTTP ਜਾਂ stdio ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਖੋਜ ਅਤੇ ਟੂਲ ਚਲਾਉਣ ਦੇ ਤਰੀਕੇ ਦਿਖਾਉਂਦੇ ਹਨ।

## ਅੱਗੇ ਕੀ

ਅੱਗੇ ਵਧੋ [LLM ਕਲਾਇੰਟ ਪਾਠ ਵੱਲ](../03-llm-client/README.md).

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

### ਆਮ ਸਮੱਸਿਆਵਾਂ

1. **ਕਨੈਕਸ਼ਨ ਰੱਦ ਹੋਇਆ**: Java ਲਈ, ਸਰਵਰ ਅਤੇ ਐਂਡਪੌਇੰਟ ਦੀ ਜਾਂਚ ਕਰੋ।
2. **ਮੋਡੀਊਲ ਨਹੀਂ ਮਿਲਿਆ**: ਆਪਣੀ ਭਾਸ਼ਾ ਲਈ ਲੋੜੀਂਦਾ MCP SDK ਇੰਸਟਾਲ ਕਰੋ
3. **ਇਜਾਜ਼ਤ ਰੱਦ ਕੀਤੀ ਗਈ**: stdio ਟ੍ਰਾਂਸਪੋਰਟ ਲਈ ਫ਼ਾਈਲ ਇਜਾਜ਼ਤਾਂ ਦੀ ਜਾਂਚ ਕਰੋ
4. **ਟੂਲ ਨਹੀਂ ਮਿਲਿਆ**: ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਸਰਵਰ ਉਮੀਦ ਕੀਤੇ ਟੂਲ ਲਾਗੂ ਕਰਦਾ ਹੈ

### ਡੀਬੱਗ ਕਰਨ ਦੇ ਸੁਝਾਅ

1. **ਵਿਸਤ੍ਰਿਤ ਲੌਗਿੰਗ ਚਾਲੂ ਕਰੋ** ਆਪਣੇ MCP SDK ਵਿੱਚ
2. **ਸਰਵਰ ਲੌਗ ਜਾਂਚੋ** ਗ਼ਲਤੀ ਸੁਨੇਹਿਆਂ ਲਈ
3. **ਟੂਲ ਦੇ ਨਾਂ ਅਤੇ ਸਿਗਨੇਚਰ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ** ਕਿ ਉਹ ਕਲਾਇੰਟ ਅਤੇ ਸਰਵਰ ਵਿਚਕਾਰ ਮੇਲ ਖਾਂਦੇ ਹਨ
4. **ਪਹਿਲਾਂ MCP Inspector ਨਾਲ ਜਾਂਚੋ** ਸਰਵਰ ਦੀ ਕਾਰਗੁਜ਼ਾਰੀ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨ ਲਈ

## ਸੰਬੰਧਿਤ ਦਸਤਾਵੇਜ਼

- [ਮੁੱਖ ਕਲਾਇੰਟ ਟਿਊਟੋਰਿਅਲ](./README.md)
- [MCP ਸਰਵਰ ਦੀਆਂ ਉਦਾਹਰਨਾਂ](../01-first-server/README.md)
- [LLM ਨਾਲ MCP ਏਕੀਕਰਨ](../03-llm-client/README.md)
- [ਅਧਿਕਾਰਤ MCP ਦਸਤਾਵੇਜ਼](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->