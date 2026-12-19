# Cliente LLM de calculadora

> [!NOTE]
> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Ele usa LangChain4j 1.24.1 e Spring Boot 4.1.2. O cliente seleciona explicitamente
> `2026-07-28`, portanto nunca recorre silenciosamente a um handshake legado.
> Inicie o servidor do capítulo 1 com o transporte `MODERN` do Spring AI 2.1.0.

Uma aplicação Java que demonstra como usar LangChain4j para se conectar a um serviço MCP (Protocolo de Contexto de Modelo) de calculadora pela API compatível com OpenAI da MiniMax.
Um LLM é um modelo de linguagem de grande porte. Uma definição de ferramenta informa ao modelo quais
operações estão disponíveis e quais argumentos elas aceitam.

## O que você vai aprender

Conectar um modelo a um servidor de calculadora e inspecionar as respostas.

## Pré-requisitos

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (ou use o wrapper do Maven incluído)
- Uma chave de API da MiniMax
- O [servidor de calculadora](../../../01-first-server/solution/java/README.md)
  em execução em `http://127.0.0.1:8080/mcp`

Execute os comandos neste diretório. As solicitações ao provedor podem gerar cobranças.
Os prompts de exemplo e as definições de ferramentas são enviados à MiniMax; use
exemplos não confidenciais se você os alterar.

Para cada chamada de ferramenta sugerida pelo modelo, revise o nome e os argumentos exibidos.
Digite `y` para aprová-la; qualquer outra resposta, ou a execução sem um
terminal interativo, nega a chamada. A aprovação não garante que uma ferramenta seja segura.

## Obter uma chave de API

Este aplicativo usa a API compatível com OpenAI da MiniMax. Siga estas etapas para obter sua chave e o endpoint:

### 1. Escolha um endpoint
1. Use `https://api.minimax.io/v1` para o endpoint global
2. Use `https://api.minimaxi.com/v1` para o endpoint da China

### 2. Crie uma chave de API
1. Crie uma chave de API da MiniMax na sua conta MiniMax
2. Guarde a chave em um local seguro

### 3. Defina as variáveis de ambiente

#### No Windows (Prompt de Comando):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### No Windows (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### No macOS/Linux:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## Configuração e instalação

1. **Clone ou acesse o diretório do projeto**

2. **Instale as dependências**:
   ```cmd
   mvnw clean install
   ```
   No macOS/Linux:
   ```bash
   ./mvnw clean install
   ```
   Ou, se o Maven estiver instalado globalmente:
   ```cmd
   mvn clean install
   ```

3. **Configure as variáveis de ambiente** (consulte a seção "Obtendo a chave de API" acima)

4. **Inicie o serviço MCP de calculadora**:
   Inicie o servidor de calculadora vinculado antes do cliente. Seu endpoint HTTP
   Streamable é `http://127.0.0.1:8080/mcp`.

## Execute o aplicativo

No Windows:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

No macOS/Linux:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## O que o aplicativo faz

O aplicativo demonstra três interações principais com o serviço de calculadora:

1. **Adição**: Calcula a soma de 24.5 e 17.3
2. **Raiz quadrada**: Calcula a raiz quadrada de 144
3. **Ajuda**: Mostra as funções de calculadora disponíveis

## Saída esperada

Quando a execução for bem-sucedida, você verá uma saída semelhante a:
A redação do modelo e as escolhas de ferramentas podem variar.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Solução de problemas

### Problemas comuns

1. **"OPENAI_API_KEY variável de ambiente não definida"**
   - Defina `OPENAI_API_KEY` no mesmo terminal em que você executa o aplicativo.
   - Se abrir um novo terminal, defina-a novamente antes de executar o aplicativo.

2. **Conexão recusada a `127.0.0.1:8080`**
   - Verifique se o serviço MCP de calculadora está em execução na porta 8080
   - Verifique se outro serviço está usando a porta 8080

3. **"Falha na autenticação"**
   - Verifique se sua chave de API é válida
   - Verifique se `OPENAI_BASE_URL` corresponde ao endpoint que você pretendia usar

4. **Erros de compilação do Maven**
   - Verifique se você está usando Java 25 LTS: `java -version`
   - Tente limpar a compilação: `mvnw clean`

### Depuração

Para ativar o registro de depuração, adicione o seguinte argumento da JVM ao executar:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Os logs podem conter dados das solicitações; use exemplos não confidenciais e revise-os
antes de compartilhá-los.

## Configuração

O aplicativo está configurado para:

- Usar `MiniMax-M3.1-Flash` por padrão; defina `MINIMAX_MODEL_ID=MiniMax-M3` para o
  outro modelo atual
- Preservar valores legados ou personalizados `MINIMAX_MODEL_ID` configurados explicitamente;
  a disponibilidade depende do seu endpoint
- Conectar-se a `OPENAI_BASE_URL` quando estiver definido; caso contrário, usar `https://api.minimaxi.com/v1` quando `MINIMAX_REGION=cn_zh`, ou `https://api.minimax.io/v1` por padrão
- Conectar-se ao serviço MCP em `http://127.0.0.1:8080/mcp` (HTTP Streamable)
- Usar um tempo limite de 60 segundos para as solicitações

## Dependências

Principais dependências usadas neste projeto:
- **LangChain4j**: Para integração com IA e gerenciamento de ferramentas
- **LangChain4j MCP**: Para suporte ao Protocolo de Contexto de Modelo
- **LangChain4j OpenAI oficial**: Para integração com a API compatível com OpenAI da MiniMax
- **Spring Boot**: Para a estrutura do aplicativo e injeção de dependências

## Testar sem credenciais de serviços em nuvem

Execute `mvn clean verify` para executar os testes de solicitações ao modelo com mocks locais,
além de um teste de fixture MCP com o protocolo atual que exercita a fábrica
de clientes de produção. Nenhuma solicitação à MiniMax ou ao Azure é feita. Chamadas a modelos ativos exigem suas
próprias credenciais e não são comprovadas pela suíte offline.

## Licença

Consulte a [licença](../../../../../../LICENSE) do repositório para ver os detalhes.

## Verifique sua compreensão

O teste offline comprova que as credenciais do seu provedor funcionam? Não. Chamadas ativas
exigem suas próprias credenciais e uma implantação disponível.

## Resumo

O cliente conecta um modelo às ferramentas de calculadora expostas pelo servidor MCP.

## Próximos passos

Continue com [o uso de um servidor no VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->