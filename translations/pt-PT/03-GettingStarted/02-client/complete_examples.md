# Exemplos de clientes MCP autónomos

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Estes exemplos autónomos complementam o [tutorial do cliente](./README.md).
Escolhe uma linguagem para veres como um cliente descobre um servidor e chama as respetivas ferramentas.
Nem todos os exemplos disponibilizam as mesmas operações.

## O que vais aprender

Identificar o transporte, iniciar um cliente e inspecionar os resultados das ferramentas.

## Pré-requisitos

Conclui as lições do [primeiro servidor](../01-first-server/README.md) e do
[primeiro cliente](./README.md) . Instala o runtime da linguagem e as
dependências indicadas para o exemplo que escolheres. Java liga-se a um servidor que já esteja
em execução; os outros exemplos iniciam o respetivo servidor através da entrada e
saída (padrão (stdio)).

## Clientes disponíveis

### 1. Cliente Java (`client_example_java.java`)

- **Transporte**: HTTP com transmissão contínua
- **Servidor de destino**: `http://127.0.0.1:8080/mcp`
- **Funcionalidades**:
  - Descoberta moderna e capacidades do servidor
  - Listagem de ferramentas
  - Operações da calculadora (adicionar, subtrair, multiplicar, dividir, ajuda)
  - Apresenta os resultados das ferramentas

**Para executar:**

O ficheiro declara `SDKClient` e utiliza o SDK Java moderno oficial 2.2.0.
Inicia o primeiro servidor Java e, em seguida, compila esta cópia autónoma com Java 25
e Maven 3.9.16 a partir deste diretório. Este exemplo do PowerShell utiliza um diretório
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

Remove esse diretório temporário específico quando terminares.
O resultado inclui as ferramentas disponíveis e os resultados das operações
da calculadora e da ferramenta de ajuda.

### 2. Cliente# C# (`client_example_csharp.cs`)

- **Transporte**: stdio (Entrada padrão/Saída)
- **Servidor de destino**: O primeiro servidor compilado em .NET, iniciado com `dotnet`
- **Funcionalidades**:
  - Arranque automático do servidor através do transporte stdio
  - Listagem de ferramentas
  - A `add` ferramenta (o# SDK publica o método `Add` como `add`)
  - Extração do resultado de texto de `CallToolResult`

**Para executar:** utiliza o SDK .NET 10.0.404. A partir deste diretório, compila o servidor
e, em seguida, cria um projeto de consola junto ao exemplo:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

A lista de ferramentas e os resultados de `Add 5 + 3 = Sum 8` são apresentados no resultado.
Escolhe um `csharp-example` diretório novo para não substituíres ficheiros existentes.

### 3. Cliente TypeScript (`client_example_typescript.ts`)

- **Transporte**: stdio (Entrada padrão/Saída)
- **Servidor de destino**: O servidor TypeScript de `01-first-server/solution/typescript`
- **Funcionalidades**:
  - Listagem de ferramentas e da ferramenta `add` ferramenta
  - Listagem e leitura de modelos de recursos `greeting://World`
  - Listagem de prompts e do `review-code` prompt
  - Fecha a ligação para que o processo termine

**Para executar:** com Node.js 26.14.0, o cliente inicia o servidor com
`node build/index.js`, por isso, executa-o a partir do projeto TypeScript do primeiro servidor.
Verifica se `src/client_example_typescript.ts` não existe antes de copiares:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

O resultado inclui `Add 5 + 3 = 8`, um recurso de saudação e o prompt de revisão.
A cópia fica no diretório `src` do projeto do primeiro servidor.

### 4. Cliente Python (`client_example_python.py`)

- **Transporte**: stdio (Entrada padrão/Saída)  
- **Servidor de destino**: O servidor Python de `01-first-server/solution/python`
- **Funcionalidades**:
  - Padrão assíncrono/await para operações
  - Descoberta de ferramentas e as ferramentas `add` e `subtract` ferramentas
  - Listagem e leitura de modelos de recursos `greeting://World`

**Para executar:** a partir deste diretório, utiliza o CPython 3.13.17 e um ambiente virtual
com o SDK Python MCP instalado. Consulta o guia do
[primeiro servidor Python](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

O resultado apresenta as ferramentas, os resultados da adição e da subtração, e uma saudação.
A representação exata dos resultados estruturados depende do SDK.

## Principais diferenças entre implementações

| Linguagem | Transporte | Arranque do servidor | Execução | SDK |
| --- | --- | --- | --- | --- |
| Java | HTTP com transmissão contínua | Externo | Síncrona | SDK Java MCP |
| C## | stdio | Automático | Assíncrona/await | SDK .NET MCP |
| TypeScript | stdio | Automático | Assíncrona/await | SDK Node MCP |
| Python | stdio | Automático | AsyncIO | SDK Python MCP |

## Verifica a tua compreensão

Que exemplo precisa de um servidor iniciado separadamente? O cliente Java; os clientes
stdio iniciam os respetivos servidores.

## Resumo

Estes clientes demonstram a descoberta e a chamada de ferramentas através de HTTP ou stdio.

## O que se segue

Continua para a [lição sobre clientes LLM](../03-llm-client/README.md).

## Resolução de problemas

### Problemas comuns

1. **Ligação recusada**: No Java, verifica o servidor e o endpoint.
2. **Módulo não encontrado**: Instala o SDK MCP necessário para a tua linguagem
3. **Permissão negada**: Verifica as permissões dos ficheiros para o transporte stdio
4. **Ferramenta não encontrada**: Confirma que o servidor implementa as ferramentas esperadas

### Sugestões de depuração

1. **Ativa o registo detalhado** no teu SDK MCP
2. **Verifica os registos do servidor** à procura de mensagens de erro
3. **Confirma que os nomes e as assinaturas das ferramentas** coincidem entre o cliente e o servidor
4. **Testa primeiro com o MCP Inspector** para validar o funcionamento do servidor

## Documentação relacionada

- [Tutorial principal do cliente](./README.md)
- [Exemplos de servidores MCP](../01-first-server/README.md)
- [MCP com integração de LLM](../03-llm-client/README.md)
- [Documentação oficial do MCP](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->