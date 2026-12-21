# Cliente LLM de calculadora

> [!NOTE]
> Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Utiliza LangChain4j 1.24.1 e Spring Boot 4.1.2. O cliente seleciona explicitamente
> `2026-07-28`, pelo que nunca recorre silenciosamente a um handshake legado.
> Inicie o servidor do capítulo 1 com o `MODERN` transporte.

Uma aplicação Java que demonstra como utilizar LangChain4j para ligar a um MCP (Protocolo de Contexto de Modelo) serviço de calculadora através da API compatível com OpenAI da MiniMax.
Um LLM é um modelo de linguagem de grande dimensão. Uma definição de ferramenta indica ao modelo quais as
operações disponíveis e que argumentos aceitam.

## O que vai aprender

Ligar um modelo a um servidor de calculadora e analisar as respetivas respostas.

## Pré-requisitos

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (ou utilizar o Maven Wrapper incluído)
- Uma chave de API da MiniMax
- O [servidor de calculadora](../../../01-first-server/solution/java/README.md)
  em execução em `http://127.0.0.1:8080/mcp`

Execute os comandos a partir deste diretório. Os pedidos ao fornecedor podem ter custos.
Os exemplos de pedidos e as definições das ferramentas são enviados para a MiniMax; utilize
exemplos não confidenciais se os alterar.

Para cada chamada de ferramenta sugerida pelo modelo, reveja o nome e os argumentos apresentados.
Introduza `y` para aprovar; qualquer outra resposta, ou a execução sem uma
consola interativa, recusa a chamada. A aprovação não garante que uma ferramenta seja segura.

## Obter uma chave de API

Esta aplicação utiliza a API compatível com OpenAI da MiniMax. Siga estes passos para obter a sua chave e o endpoint:

### 1. Escolha um endpoint
1. Utilize `https://api.minimax.io/v1` para o endpoint global
2. Utilize `https://api.minimaxi.com/v1` para o endpoint da China

### 2. Crie uma chave de API
1. Crie uma chave de API MiniMax a partir da sua conta MiniMax
2. Guarde a chave num local seguro

### 3. Defina as variáveis de ambiente

#### No Windows (Linha de Comandos):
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

1. **Clone o projeto ou navegue até ao respetivo diretório**

2. **Instale as dependências**:
   ```cmd
   mvnw clean install
   ```
   No macOS/Linux:
   ```bash
   ./mvnw clean install
   ```
   Ou, se tiver o Maven instalado globalmente:
   ```cmd
   mvn clean install
   ```

3. **Configure as variáveis de ambiente** (consulte a secção «Obter uma chave de API» acima)

4. **Iniciar o serviço MCP Calculator**:
   Inicie o servidor de calculadora associado antes do cliente. O respetivo endpoint
   é `http://127.0.0.1:8080/mcp`.

## Executar a aplicação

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

## O que faz a aplicação

A aplicação demonstra três interações principais com o serviço de calculadora:

1. **Adição**: Calcula a soma de 24.5 e 17.3
2. **Raiz quadrada**: Calcula a raiz quadrada de 144
3. **Ajuda**: Apresenta as funções de calculadora disponíveis

## Resultado esperado

Quando a execução é bem-sucedida, deverá ver um resultado semelhante a:
A formulação do modelo e a escolha das ferramentas podem variar.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Resolução de problemas

### Problemas comuns

1. **"OPENAI_API_KEY a variável de ambiente não está definida"**
   - Defina `OPENAI_API_KEY` no mesmo terminal em que executa a aplicação.
   - Se abrir um novo terminal, defina-a novamente antes de executar a aplicação.

2. **Ligação recusada a `127.0.0.1:8080`**
   - Certifique-se de que o serviço de calculadora MCP está em execução na porta 8080
   - Verifique se outro serviço está a utilizar a porta 8080

3. **"Falha na autenticação"**
   - Verifique se a sua chave de API é válida
   - Verifique se `OPENAI_BASE_URL` corresponde ao endpoint que pretendia utilizar

4. **Erros de compilação do Maven**
   - Certifique-se de que está a utilizar Java 25 LTS: `java -version`
   - Experimente limpar a compilação: `mvnw clean`

### Depuração

Para ativar o registo de depuração, adicione o seguinte argumento da JVM durante a execução:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Os registos podem conter dados dos pedidos; utilize exemplos não confidenciais e reveja-os
antes de os partilhar.

## Configuração

A aplicação está configurada para:

- Utilizar `MiniMax-M3.1-Flash` por predefinição; defina `MINIMAX_MODEL_ID=MiniMax-M3` para o
  outro modelo atual
- Preservar os valores legados ou personalizados `MINIMAX_MODEL_ID` configurados explicitamente; a
  disponibilidade depende do seu endpoint
- Ligar a `OPENAI_BASE_URL` quando estiver definido; caso contrário, utilizar `https://api.minimaxi.com/v1` quando `MINIMAX_REGION=cn_zh`, ou `https://api.minimax.io/v1` por predefinição
- Ligar ao serviço MCP em `http://127.0.0.1:8080/mcp` (HTTP em fluxo)
- Utilizar um tempo limite de 60 segundos para os pedidos

## Dependências

Principais dependências utilizadas neste projeto:
- **LangChain4j**: Para integração de IA e gestão de ferramentas
- **LangChain4j MCP**: Para suporte do Protocolo de Contexto de Modelo
- **LangChain4j OpenAI official**: Para integração com a API compatível com OpenAI da MiniMax
- **Spring Boot**: Para a framework da aplicação e injeção de dependências

## Testar sem credenciais na nuvem

Execute `mvn clean verify` para executar os testes de pedidos ao modelo com simulações locais,
bem como um teste de fixture MCP com o protocolo atual que exercita a fábrica
de clientes de produção. Não são efetuados pedidos à MiniMax nem ao Azure. As chamadas a modelos em produção requerem as suas
próprias credenciais e não são validadas pela bateria de testes offline.

## Licença

Consulte a [licença](../../../../../../LICENSE) do repositório para obter mais informações.

## Verifique o que aprendeu

O teste offline comprova que as suas credenciais do fornecedor funcionam? Não. As chamadas em produção
requerem as suas próprias credenciais e uma implementação disponível.

## Resumo

O cliente liga um modelo às ferramentas de calculadora disponibilizadas pelo servidor MCP.

## O que se segue

Continue com [a utilização de um servidor no VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->