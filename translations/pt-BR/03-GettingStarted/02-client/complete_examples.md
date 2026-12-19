# Exemplos de clientes MCP independentes

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Estes exemplos independentes complementam o [tutorial do cliente](./README.md).
Escolha uma linguagem para ver como um cliente descobre um servidor e chama suas ferramentas.
Nem todos os exemplos oferecem as mesmas operações.

## O que você vai aprender

Identificar o transporte, iniciar um cliente e inspecionar os resultados de suas ferramentas.

## Pré-requisitos

Conclua as lições do [primeiro servidor](../01-first-server/README.md) e do
[primeiro cliente](./README.md) . Instale o ambiente de execução da linguagem e as
dependências listadas para o exemplo escolhido. O Java se conecta a um servidor que já está
em execução; os outros exemplos iniciam seus servidores pela entrada e
saída (stdio).

## Clientes disponíveis

### 1. Cliente Java (`client_example_java.java`)

- **Transporte**: HTTP com streaming
- **Servidor de destino**: `http://127.0.0.1:8080/mcp`
- **Recursos**:
  - Descoberta moderna e recursos do servidor
  - Listagem de ferramentas
  - Operações da calculadora (adicionar, subtrair, multiplicar, dividir, ajuda)
  - Imprime os resultados das ferramentas

**Para executar::**

O arquivo declara `SDKClient` e usa o SDK oficial moderno do Java 2.2.0.
Inicie o primeiro servidor Java e, em seguida, compile esta cópia independente com Java 25
e Maven 3.9.16 a partir deste diretório. Este exemplo do PowerShell usa um diretório
de saída temporário sem substituir o código-fonte da solução:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Remova esse diretório temporário específico quando terminar.
A saída inclui as ferramentas disponíveis e os resultados das operações
da calculadora e da ferramenta de ajuda.

### 2. C# Cliente (`client_example_csharp.cs`)

- **Transporte**: Stdio (Entrada padrão/Saída)
- **Servidor de destino**: O primeiro servidor .NET compilado, iniciado com `dotnet`
- **Recursos**:
  - Inicialização automática do servidor pelo transporte stdio
  - Listagem de ferramentas
  - A `add` ferramenta (o SDK C# publica o método `Add` como `add`)
  - Extração de resultados de texto de `CallToolResult`

**Para executar::** use o .NET SDK 10.0.404. A partir deste diretório, compile o servidor,
e então crie um projeto de console ao lado do exemplo:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

A lista de ferramentas e `Add 5 + 3 = Sum 8` aparecem na saída.
Escolha um novo `csharp-example` diretório para não substituir arquivos existentes.

### 3. Cliente TypeScript (`client_example_typescript.ts`)

- **Transporte**: Stdio (Entrada padrão/Saída)
- **Servidor de destino**: O servidor TypeScript de `01-first-server/solution/typescript`
- **Recursos**:
  - Listagem de ferramentas e a `add` ferramenta
  - Listagem e leitura de modelos de recursos `greeting://World`
  - Listagem de prompts e o `review-code` prompt
  - Fecha a conexão para que o processo seja encerrado

**Para executar::** com Node.js 26.14.0, o cliente inicia o servidor com
`node build/index.js`, então execute-o a partir do projeto TypeScript do primeiro servidor.
Verifique se `src/client_example_typescript.ts` não existe antes de copiar:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

A saída inclui `Add 5 + 3 = 8`, um recurso de saudação e o prompt de revisão.
A cópia permanece no diretório `src` do projeto do primeiro servidor.

### 4. Cliente Python (`client_example_python.py`)

- **Transporte**: Stdio (Entrada padrão/Saída)  
- **Servidor de destino**: O servidor Python de `01-first-server/solution/python`
- **Recursos**:
  - Assíncrono/padrão await para operações
  - Descoberta de ferramentas e as ferramentas `add` e `subtract` tools
  - Listagem e leitura de modelos de recursos `greeting://World`

**Para executar::** neste diretório, use o CPython 3.13.17 e um ambiente virtual
com o SDK MCP para Python instalado. Consulte o guia do
[primeiro servidor Python](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

A saída lista ferramentas, resultados de adição e subtração e uma saudação.
A representação exata dos resultados estruturados depende do SDK.

## Principais diferenças entre as implementações

| Linguagem | Transporte | Inicialização do servidor | Execução | SDK |
| --- | --- | --- | --- | --- |
| Java | HTTP com streaming | Externa | Síncrona | SDK MCP para Java |
| C# | Stdio | Automática | Assíncrona/await | SDK MCP para .NET |
| TypeScript | Stdio | Automática | Assíncrona/await | SDK MCP para Node |
| Python | Stdio | Automática | AsyncIO | SDK MCP para Python |

## Verifique sua compreensão

Qual exemplo precisa de um servidor iniciado separadamente? O cliente Java; os clientes stdio
iniciam seus servidores.

## Resumo

Estes clientes demonstram a descoberta e as chamadas de ferramentas usando HTTP ou stdio.

## O que vem a seguir

Continue para a lição sobre [clientes LLM](../03-llm-client/README.md).

## Solução de problemas

### Problemas comuns

1. **Conexão recusada**: No Java, verifique o servidor e o endpoint.
2. **Módulo não encontrado**: Instale o SDK MCP necessário para sua linguagem
3. **Permissão negada**: Verifique as permissões de arquivo para o transporte stdio
4. **Ferramenta não encontrada**: Verifique se o servidor implementa as ferramentas esperadas

### Dicas de depuração

1. **Ative o registro detalhado** no seu SDK MCP
2. **Verifique os logs do servidor** para encontrar mensagens de erro
3. **Verifique se os nomes e as assinaturas das ferramentas** correspondem entre o cliente e o servidor
4. **Teste primeiro com o MCP Inspector** para validar o funcionamento do servidor

## Documentação relacionada

- [Tutorial principal do cliente](./README.md)
- [Exemplos de servidores MCP](../01-first-server/README.md)
- [MCP com integração a LLM](../03-llm-client/README.md)
- [Documentação oficial do MCP](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->