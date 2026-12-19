# Depuração com o MCP Inspector

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Iniciante. **Estimativa de planeamento:** 30–45 minutos, sem contar a configuração.
**Pré-requisito:** [O seu primeiro servidor](../01-first-server/README.md) e
[HTTP Streamable](../06-http-streaming/README.md).

**Percurso:** [Anterior: HTTP Streamable](../06-http-streaming/README.md) |
[Seguinte: Segurança do MCP](../../02-Security/README.md).

> [!NOTE]
> Os exemplos de rede neste guia utilizam o transporte **HTTP Streamable** e o
> (`--transport http`) endpoint `/mcp` HTTP+SSE mais antigo
> transporte (`/sse` O endpoint) foi preterido na especificação MCP `2025-03-26`; utilize-o
> `--transport sse` apenas para testar servidores antigos que ainda não foram migrados.

O **MCP Inspector** é uma ferramenta de depuração essencial que lhe permite testar e resolver interativamente problemas nos seus servidores MCP sem precisar de uma aplicação anfitriã de IA completa. Pense nele como o «Postman para MCP»: disponibiliza uma interface visual para enviar pedidos, ver respostas e compreender o comportamento do servidor.

## O que vai aprender

Ligar o Inspector a um servidor, inspecionar as respetivas ferramentas e respostas e utilizar os detalhes dos
erros para resolver problemas de um pedido.

## Porquê utilizar o MCP Inspector?

Ao criar servidores MCP, irá deparar-se frequentemente com estes desafios:

- **"O meu servidor está sequer em execução?"** — O Inspector apresenta o estado da ligação
- **"As minhas ferramentas estão registadas corretamente?"** — O Inspector apresenta todas as ferramentas disponíveis
- **"Qual é o formato da resposta?"** — O Inspector apresenta as respostas JSON completas
- **"Porque é que esta ferramenta não funciona?"** — O Inspector apresenta mensagens de erro detalhadas

## Pré-requisitos

- Node.js 26.14.0 LTS (utilizado para verificações da linha de comandos)
- npm (incluído no Node.js)
- Um servidor MCP para testar (consulte [Módulo 3.1 — Primeiro servidor](../01-first-server/README.md))

## Instalação

O Inspector 2.17.0 é afetado por um [aviso de segurança a montante](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
Utilize, em vez disso, a versão corrigida 2.18.0.

Estes comandos requerem que o Inspector 2.18.0 esteja disponível no seu registo npm.
Se o registo não encontrar essa versão, utilize as
[instruções para compilar a partir do código-fonte](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
como alternativa apenas para a CLI, em vez de utilizar uma versão mais antiga.

### Opção 1: Executar com npx (Recomendado para testes rápidos)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### Opção 2: Instalar globalmente

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### Opção 3: Adicionar ao seu projeto

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

Adicione a `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Ligar ao seu servidor

Selecione a geração do protocolo **moderna** na interface. Os comandos da CLI têm de incluir
`--protocol-era modern`; o predefinido para um destino ad hoc pode ser a geração antiga.
A alternativa de compilação a partir do código-fonte acima abrange a CLI, não a interface Web.

Para obter um exemplo local completo, siga o
[guia do primeiro servidor TypeScript](../01-first-server/solution/typescript/README.md):
instale-o e compile-o; em seguida, utilize o comando da CLI do Inspector para listar a `add`
ferramenta. Os comandos abaixo utilizam caminhos de servidor de exemplo; substitua-os pelos caminhos
do seu próprio servidor.

### Servidores stdio (Processo local)

Para servidores que comunicam através da entrada padrão e da/saída:

O Inspector inicia o servidor com um ambiente mínimo, pelo que as variáveis do shell
não são transmitidas automaticamente. Utilize `-e` apenas para valores não confidenciais.
Para servidores que necessitam de credenciais, utilize um mecanismo seguro para as credenciais
adequado ao seu ambiente, em vez de incluir segredos nos argumentos.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Os argumentos dos comandos podem aparecer nas listas de processos e no histórico do shell. Não
inclua credenciais reais na linha de comandos.

### Servidores HTTP Streamable (Rede)

Para servidores em execução como serviços HTTP:

1. Inicie primeiro o servidor:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Inicie o Inspector e estabeleça a ligação:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Descrição geral da interface do Inspector

O diagrama conceptual seguinte ilustra uma sessão do Inspector; não é
uma captura de ecrã exata da interface atual:

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Testar ferramentas

### Listar as ferramentas disponíveis

Um esquema de entrada descreve os parâmetros aceites por uma ferramenta.

1. Clique no separador **Ferramentas** do Inspector
2. O Inspector chama automaticamente `tools/list`
3. Verá todas as ferramentas registadas, com:
   - Nome da ferramenta
   - Descrição
   - Esquema de entrada (parâmetros)

### Invocar uma ferramenta

1. Selecione uma ferramenta na lista
2. Preencha os parâmetros obrigatórios no formulário
3. Clique em **Executar ferramenta**
4. Veja a resposta no painel de resultados

**Exemplo: testar uma ferramenta de calculadora**

Este é um resultado ilustrativo; o texto exato depende do servidor.

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### Depurar erros de ferramentas

Quando uma ferramenta falha, o Inspector apresenta:

O que se segue é um erro de protocolo ilustrativo. Algumas falhas de ferramentas, por sua vez,
devolvem um resultado da ferramenta com `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

Códigos de erro comuns:
| Código | Significado |
|------|---------|
| -32700 | Erro de análise (JSON inválido) |
| -32600 | Pedido inválido |
| -32601 | Método não encontrado |
| -32602 | Parâmetros inválidos |
| -32603 | Erro interno |

---

## Testar recursos

### Listar recursos

Um URI identifica um recurso; o respetivo tipo MIME descreve o tipo de conteúdo que
devolve, como `application/json`.

1. Clique no separador **Recursos** do Inspector
2. O Inspector chama `resources/list`
3. Verá:
   - URIs dos recursos
   - Nomes e descrições
   - Tipos MIME

### Ler um recurso

1. Selecione um recurso
2. Clique em **Ler recurso**
3. Veja o conteúdo devolvido

**Resultado ilustrativo:** O recurso e o conteúdo do seu servidor serão diferentes.

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## Testar pedidos

### Listar pedidos

1. Clique no separador **Pedidos** do Inspector
2. O Inspector chama `prompts/list`
3. Veja os modelos de pedidos disponíveis

### Obter um pedido

1. Selecione um pedido
2. Preencha os argumentos obrigatórios
3. Clique em **Obter pedido**
4. Veja as mensagens do pedido apresentadas

---

## Analisar o registo de mensagens

O registo de mensagens mostra as mensagens do protocolo MCP. `2026-07-28` não tem
`initialize` handshake e não é necessário fazer primeiro qualquer pedido. Todos os servidores TÊM de
implementar `server/discover`; um cliente PODE chamá-lo ou PODE enviar primeiro um
pedido normal, uma vez que cada pedido inclui a sua própria versão e capacidades
em `_meta`.

As duas transcrições abaixo são **exemplos de duas ordenações válidas**, e não uma regra
seguida pelo Inspector ou por qualquer outro cliente. Estão abreviadas: omitem
metadados obrigatórios do pedido e conteúdo para facilitar a leitura. Utilize o
[exemplo HTTP manual completo](../08-testing/README.md#manual-testing) para pedidos em bruto.

**Exemplo A: este cliente começa por fazer a descoberta.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Exemplo B: este cliente ignora a descoberta.** `tools/list` é o primeiro pedido moderno
e é bem-sucedido:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

O passo `first-request-without-discovery` no
[registo de comunicação 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) verifica
o Exemplo B com um servidor real. Execute-o com
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### O que deve observar

- **Pedido/Pares de respostas**: Cada `→` deve ter uma correspondência `←`
- **Mensagens de erro**: Procure `"error"` nas respostas
- **Tempos**: Intervalos longos podem indicar problemas de desempenho
- **Versão do protocolo**: O campo `_meta` de cada pedido declara uma versão das versões do servidor `supportedVersions`; uma versão não suportada devolve um erro `-32022`

---

## Integração com o VS Code

Pode executar o Inspector diretamente a partir do VS Code:

### Utilizar o launch.json

Abra o exemplo compilado [de primeiro servidor TypeScript](../01-first-server/solution/typescript/README.md)
como espaço de trabalho do VS Code. As configurações seguintes utilizam o respetivo
`build/index.js`; compile primeiro o exemplo.

Comece por gerar um token aleatório novo `MCP_INSPECTOR_API_TOKEN` no ambiente
utilizado para iniciar o VS Code. Por exemplo, numa shell com Node.js disponível:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Inicie o VS Code a partir desse ambiente, para que as respetivas tarefas e configurações de execução
herdem o mesmo valor. Não partilhe o token.

Adicione a `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.18.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### Utilizar tarefas

Adicione a `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

A tarefa e o browser utilizam o mesmo token fornecido pelo ambiente. A tarefa desativa
a janela própria do browser do Inspector; o respetivo `endsPattern` aguarda pela mensagem de que o serviço Web está
pronto. Mantenha o token e o URL local privados.

---

## Cenários comuns de depuração

### Cenário 1: o servidor não consegue estabelecer ligação

**Sintomas:** O Inspector apresenta «Desligado» ou fica bloqueado em «A ligar…»

**Lista de verificação:**
1. ✅ O comando do servidor está correto?
2. ✅ Todas as dependências estão instaladas?
3. ✅ O caminho do servidor é absoluto ou relativo ao diretório atual?
4. ✅ As variáveis de ambiente necessárias estão definidas?

**Passos de depuração:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Cenário 2: as ferramentas não aparecem

**Sintomas:** O separador Ferramentas apresenta uma lista vazia

**Causas possíveis:**
1. As ferramentas não foram registadas durante a inicialização do servidor
2. O servidor falhou após o arranque
3. `tools/list` o processador devolveu um array vazio

**Passos de depuração:**
1. Verifique se o registo de mensagens contém uma resposta `tools/list` de
2. Adicione registos ao código de registo das ferramentas
3. Verifique se os `@mcp.tool()` decoradores estão presentes (Python)

### Cenário 3: a ferramenta devolve um erro

**Sintomas:** A chamada à ferramenta devolve uma resposta de erro

**Abordagem de depuração:**
1. Leia atentamente a mensagem de erro
2. Verifique se os tipos dos parâmetros correspondem ao esquema
3. Adicione try/catch com mensagens de erro detalhadas
4. Verifique se os registos do servidor contêm rastos da pilha

**Exemplo de tratamento de erros melhorado:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Cenário 4: o conteúdo do recurso está vazio

**Sintomas:** O recurso é devolvido, mas o conteúdo está vazio ou é nulo

**Lista de verificação:**
1. ✅ O caminho do ficheiro ou URI está correto
2. ✅ O servidor tem permissão para ler o recurso
3. ✅ O conteúdo do recurso está a ser devolvido corretamente

---

## Funcionalidades avançadas do Inspector

### Cabeçalhos personalizados (HTTP e SSE)

Estes comandos utilizam um token de exemplo. Evite transmitir credenciais reais na
linha de comandos, onde outros processos ou o histórico do shell podem expô-las.

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Rastos da pilha para erros do Inspector

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (ou `DEBUG`) faz com que o Inspector apresente rastos da pilha completos quando ocorre uma falha. Para ver o que o servidor está a fazer, consulte a saída stderr, apresentada pelo Inspector na interface Web, e as mensagens no painel do histórico.

### Gravar sessões

O Inspector pode exportar registos de mensagens para análise posterior:
1. Clique em **Exportar registo** no painel de mensagens
2. Guarde o ficheiro JSON
3. Antes de partilhar, remova do registo credenciais, tokens, dados pessoais e outras
   informações confidenciais.

---

## Boas práticas

1. **Teste cedo e com frequência** — Utilize o Inspector durante o desenvolvimento, não apenas quando algo corre mal
2. **Comece pelo básico** — Teste a conectividade básica antes de chamadas complexas a ferramentas
3. **Verifique o esquema** — Muitos erros devem-se a incompatibilidades entre tipos de parâmetros
4. **Leia as mensagens de erro** — Os erros do MCP são normalmente descritivos
5. **Mantenha o Inspector aberto** — Ajuda a detetar problemas durante o desenvolvimento

---

## Resumo

O Inspector ajuda-o a descobrir e invocar as funcionalidades do servidor e a investigar
respostas. Utilize o modo de protocolo moderno nos exemplos desta lição.

## Verifique a sua compreensão

1. O que apresenta o Inspector quando lista ferramentas?
2. Uma chamada local bem-sucedida a uma ferramenta prova que uma implementação remota é segura?

A lista de ferramentas descreve as ferramentas disponíveis no servidor. Uma chamada bem-sucedida ajuda
a verificar o comportamento, mas não comprova a segurança de uma implementação remota.

## O que se segue

Continue para [Segurança do MCP](../../02-Security/README.md). Em seguida, explore
[autenticação simples](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), e
[segurança do Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
Depois, regresse aos tópicos de [testes](../08-testing/README.md) e
[implementação](../09-deployment/README.md).

---

## Recursos adicionais

- [Repositório do MCP Inspector no GitHub](https://github.com/modelcontextprotocol/inspector)
- [Especificação MCP — Mensagens do protocolo](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Especificação JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->