# Depuração com o MCP Inspector

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Iniciante. **Estimativa de duração:** 30–45 minutos, sem incluir a configuração.
**Pré-requisito:** [Seu primeiro servidor](../01-first-server/README.md) e
[HTTP transmitível](../06-http-streaming/README.md).

**Jornada:** [Anterior: HTTP transmitível](../06-http-streaming/README.md) |
[Próxima: segurança do MCP](../../02-Security/README.md).

> [!NOTE]
> Os exemplos de rede deste guia usam o transporte **HTTP transmitível** e o endpoint
> (`--transport http`) do servidor. O antigo transporte HTTP+SSE `/mcp` e o endpoint
> de transporte (`/sse` foram descontinuados na especificação MCP) ; use `2025-03-26`apenas para testar servidores legados que ainda não migraram.
> `--transport sse` O

MCP Inspector **é uma ferramenta essencial de depuração que permite testar e solucionar problemas dos seus servidores MCP de forma interativa, sem precisar de um aplicativo de host de IA completo. Pense nele como o "Postman para MCP": ele oferece uma interface visual para enviar solicitações, ver respostas e entender como seu servidor se comporta.** O que você vai aprender

## Conectar o Inspector a um servidor, inspecionar suas ferramentas e respostas e usar detalhes de erro

para solucionar problemas de uma solicitação.
Por que usar o MCP Inspector?

## Ao criar servidores MCP, você frequentemente encontrará estes desafios:

Meu servidor está mesmo em execução

- **"?"?"** - O Inspector mostra o status da conexão
- **"Minhas ferramentas estão registradas corretamente?"** ?"
- **"Qual é o formato da resposta?"** ?"
- **"Por que esta ferramenta não está funcionando?"** ?"

## Pré-requisitos

- Node.js 26.14.0 LTS (usado para verificações pela linha de comando)
- npm (incluído com o Node.js)
- Um servidor MCP para testar (consulte [Módulo 3.1 - Primeiro servidor](../01-first-server/README.md))

## Instalação

O Inspector 2.17.0 é afetado por um [aviso de segurança upstream](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
Use a versão corrigida 2.18.0.

Estes comandos exigem que o Inspector 2.18.0 esteja disponível no seu registro npm.
Se o registro não encontrar essa versão, use as
[instruções para compilar a partir do código-fonte](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
como alternativa somente de CLI, em vez de substituir por uma versão mais antiga.

### Opção 1: executar com npx (Recomendado para testes rápidos)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### Opção 2: instalar globalmente

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### Opção 3: adicionar ao seu projeto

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

## Conexão com seu servidor

Selecione a era do protocolo **moderna** na interface. Os comandos de CLI devem incluir
`--protocol-era modern`; o padrão para um destino ad hoc pode ser legado.
A alternativa de compilação do código-fonte acima cobre a CLI, não a interface web.

Para ver um exemplo local completo, siga o
[guia do primeiro servidor em TypeScript](../01-first-server/solution/typescript/README.md):
instale e compile-o e, em seguida, use o comando de CLI do Inspector para listar a `add`
ferramenta. Os comandos abaixo usam caminhos de servidor de exemplo; substitua-os pelos caminhos
do seu próprio servidor.

### Servidores stdio (Processo local)

Para servidores que se comunicam por entrada padrão/e saída:

O Inspector inicia o servidor com um ambiente mínimo, portanto as variáveis do shell
não são encaminhadas automaticamente. Use `-e` somente para valores não confidenciais.
Para servidores que exigem credenciais, use um mecanismo seguro de credenciais
adequado ao seu ambiente, em vez de colocar segredos nos argumentos.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Os argumentos dos comandos podem aparecer nas listas de processos e no histórico do shell. Não
coloque credenciais reais na linha de comando.

### Servidores HTTP transmitíveis (Rede)

Para servidores em execução como serviços HTTP:

1. Inicie o servidor primeiro:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Inicie o Inspector e conecte-se:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Visão geral da interface do Inspector

O diagrama conceitual a seguir ilustra uma sessão do Inspector; não é
uma captura de tela exata da interface atual:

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

## Testando ferramentas

### Listando ferramentas disponíveis

Um esquema de entrada descreve os parâmetros aceitos por uma ferramenta.

1. Clique na guia **Ferramentas** da interface
2. O Inspector chama automaticamente `tools/list`
3. Você verá todas as ferramentas registradas com:
   - Nome da ferramenta
   - Descrição
   - Esquema de entrada (parâmetros)

### Invocando uma ferramenta

1. Selecione uma ferramenta na lista
2. Preencha os parâmetros obrigatórios no formulário
3. Clique em **Executar ferramenta**
4. Veja a resposta no painel de resultados

**Exemplo: testando uma ferramenta de calculadora**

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

### Depurando erros de ferramentas

Quando uma ferramenta falha, o Inspector mostra:

A seguir, há um erro de protocolo ilustrativo. Algumas falhas de ferramentas, em vez disso,
retornam um resultado da ferramenta com `isError: true`.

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
| -32600 | Solicitação inválida |
| -32601 | Método não encontrado |
| -32602 | Parâmetros inválidos |
| -32603 | Erro interno |

---

## Testando recursos

### Listando recursos

Um URI identifica um recurso; seu tipo MIME descreve o tipo de conteúdo que ele
retorna, como `application/json`.

1. Clique na guia **Recursos** da interface
2. O Inspector chama `resources/list`
3. Você verá:
   - URIs dos recursos
   - Nomes e descrições
   - Tipos MIME

### Lendo um recurso

1. Selecione um recurso
2. Clique em **Ler recurso**
3. Veja o conteúdo retornado

**Saída ilustrativa:** O recurso e o conteúdo do seu servidor serão diferentes.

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

## Testando prompts

### Listando prompts

1. Clique na guia **Prompts** da interface
2. O Inspector chama `prompts/list`
3. Veja os modelos de prompt disponíveis

### Obtendo um prompt

1. Selecione um prompt
2. Preencha os argumentos obrigatórios
3. Clique em **Obter prompt**
4. Veja as mensagens renderizadas do prompt

---

## Análise do registro de mensagens

O registro de mensagens mostra mensagens do protocolo MCP. `2026-07-28` não tem
`initialize` handshake, e nenhuma solicitação precisa vir primeiro. Todo servidor DEVE
implementar `server/discover`; um cliente PODE chamá-lo ou PODE enviar uma
solicitação primeiro, pois cada solicitação traz sua própria versão e capacidades
em `_meta`.

As duas transcrições abaixo são **exemplos de duas ordenações válidas**, e não uma regra
seguida pelo Inspector ou por qualquer outro cliente. Elas estão abreviadas: omitem
metadados obrigatórios das solicitações e conteúdo por questão de legibilidade. Use o
[exemplo manual completo de HTTP](../08-testing/README.md#manual-testing) para solicitações brutas.

**Exemplo A: este cliente faz a descoberta primeiro.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Exemplo B: este cliente ignora a descoberta.** `tools/list` é a primeira solicitação moderna
e é bem-sucedida:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

A `first-request-without-discovery` etapa na transcrição compartilhada
[de wire 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) verifica
o Exemplo B em um servidor real. Execute-o com
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### O que observar

- **Solicitação/pares de resposta**: Cada `→` deve ter uma correspondência `←`
- **Mensagens de erro**: Procure por `"error"` nas respostas
- **Tempos**: Intervalos grandes podem indicar problemas de desempenho
- **Versão do protocolo**: O campo `_meta` de cada solicitação declara uma versão do servidor `supportedVersions`; uma versão não compatível retorna o erro `-32022`

---

## Integração com o VS Code

Você pode executar o Inspector diretamente no VS Code:

### Usando launch.json

Abra o exemplo compilado de [primeiro servidor em TypeScript](../01-first-server/solution/typescript/README.md)
como espaço de trabalho do VS Code. As configurações a seguir usam seu
`build/index.js`; compile o exemplo primeiro.

Primeiro, gere um novo `MCP_INSPECTOR_API_TOKEN` aleatório no ambiente
usado para iniciar o VS Code. Por exemplo, em um shell com Node.js disponível:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Inicie o VS Code nesse ambiente para que as tarefas e a configuração de inicialização
herdem o mesmo valor. Não compartilhe o token.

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

### Usando tarefas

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

A tarefa e o navegador usam o mesmo token fornecido pelo ambiente. A tarefa desativa
a própria janela do navegador do Inspector; seu `endsPattern` aguarda a mensagem de prontidão do serviço web
. Mantenha o token e o URL local em sigilo.

---

## Cenários comuns de depuração

### Cenário 1: o servidor não conecta

**Sintomas:** O Inspector mostra "Desconectado" ou fica parado em "Conectando..."

**Lista de verificação:**
1. ✅ O comando do servidor está correto?
2. ✅ Todas as dependências estão instaladas?
3. ✅ O caminho do servidor é absoluto ou relativo ao diretório atual?
4. ✅ As variáveis de ambiente necessárias estão definidas?

**Etapas de depuração:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Cenário 2: as ferramentas não aparecem

**Sintomas:** A guia Ferramentas mostra uma lista vazia

**Possíveis causas:**
1. As ferramentas não foram registradas durante a inicialização do servidor
2. O servidor travou após a inicialização
3. `tools/list` o manipulador retorna um array vazio

**Etapas de depuração:**
1. Verifique no registro de mensagens a resposta `tools/list` de
2. Adicione registros ao código de registro das ferramentas
3. Verifique se os `@mcp.tool()` decoradores estão presentes (Python)

### Cenário 3: a ferramenta retorna um erro

**Sintomas:** A chamada da ferramenta retorna uma resposta de erro

**Abordagem de depuração:**
1. Leia a mensagem de erro com atenção
2. Verifique se os tipos dos parâmetros correspondem ao esquema
3. Adicione um bloco try/catch com mensagens de erro detalhadas
4. Verifique os registros do servidor em busca de rastreamentos de pilha

**Exemplo de tratamento de erros aprimorado:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Cenário 4: o conteúdo do recurso está vazio

**Sintomas:** O recurso é retornado, mas o conteúdo está vazio ou é nulo

**Lista de verificação:**
1. ✅ O caminho do arquivo ou URI está correto
2. ✅ O servidor tem permissão para ler o recurso
3. ✅ O conteúdo do recurso está sendo retornado corretamente

---

## Recursos avançados do Inspector

### Cabeçalhos personalizados (HTTP e SSE)

Estes comandos usam um token de exemplo. Evite passar credenciais reais na
linha de comando, onde outros processos ou o histórico do shell podem expô-las.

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

### Rastreamentos de pilha para erros do Inspector

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (ou `DEBUG`) faz o Inspector imprimir rastreamentos de pilha completos quando ocorre uma falha. Para ver o que seu servidor está fazendo, consulte a saída stderr, que o Inspector mostra na interface web, e as mensagens no painel de histórico.

### Gravando sessões

O Inspector pode exportar registros de mensagens para análise posterior:
1. Clique em **Exportar registro** no painel de mensagens
2. Salve o arquivo JSON
3. Antes de compartilhar, remova credenciais, tokens, dados pessoais e outras
   informações confidenciais do registro.

---

## Práticas recomendadas

1. **Teste desde cedo e com frequência** - Use o Inspector durante o desenvolvimento, não apenas quando algo der errado
2. **Comece pelo simples** - Teste a conectividade básica antes de chamadas complexas a ferramentas
3. **Verifique o esquema** - Muitos erros são causados por incompatibilidades nos tipos dos parâmetros
4. **Leia as mensagens de erro** - Os erros do MCP geralmente são descritivos
5. **Mantenha o Inspector aberto** - Ele ajuda a detectar problemas durante o desenvolvimento

---

## Resumo

O Inspector ajuda a descobrir e chamar recursos do servidor e investigar
respostas. Use o modo de protocolo moderno nos exemplos desta lição.

## Verifique sua compreensão

1. O que o Inspector mostra ao listar ferramentas?
2. Uma chamada local de ferramenta bem-sucedida comprova que uma implantação remota é segura?

A lista de ferramentas descreve as ferramentas disponíveis no servidor. Uma chamada bem-sucedida ajuda
a verificar o comportamento, mas não comprova a segurança de uma implantação remota.

## O que vem a seguir

Continue para [segurança do MCP](../../02-Security/README.md). Depois, explore
[autenticação simples](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), e
[segurança do Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
Depois disso, volte a [testes](../08-testing/README.md) e
[implantação](../09-deployment/README.md).

---

## Recursos adicionais

- [Repositório do MCP Inspector no GitHub](https://github.com/modelcontextprotocol/inspector)
- [Especificação MCP - Mensagens do protocolo](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Especificação JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->