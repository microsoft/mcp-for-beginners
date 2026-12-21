# Configurando clientes host MCP populares

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Iniciante; opcional. **Estimativa de planejamento:** 45–90 minutos, sem incluir
a configuração. **Pré-requisito:** [Seu primeiro servidor](../01-first-server/README.md).

**Caminho opcional:** Volte de [seu primeiro servidor](../01-first-server/README.md);
e retorne ao [caminho de aprendizado](../README.md#your-learning-path).

> [!NOTE]
> Os exemplos HTTP deste guia usam o transporte **HTTP Streamable** , disponibilizado em
> o `/mcp` endpoint do servidor (por exemplo `http://localhost:8080/mcp`). O transporte
> HTTP+SSE mais antigo (`/sse` endpoint) foi descontinuado na especificação MCP
> `2025-03-26`; use-o apenas para servidores legados que ainda não migraram.
> Os `localhost` exemplos são apenas locais. Servidores remotos precisam de HTTPS e
> autenticação e autorização apropriadas.

Este guia aborda como configurar e usar servidores MCP com aplicativos host de IA
populares. Cada host tem sua própria abordagem de configuração. Consulte a
documentação para verificar o suporte à revisão do protocolo e aos recursos do servidor.

## O que você vai aprender

Identificar um host e seus clientes MCP, escolher uma conexão local ou HTTP e
revisar as permissões necessárias ao servidor antes de se conectar.

## O que é um host MCP?

Um **host MCP** é um aplicativo de IA que cria um cliente MCP para cada
servidor ao qual se conecta. O host é a interface que você usa; os clientes
trocam mensagens com servidores, que fornecem ferramentas e dados.

```mermaid
flowchart LR
    User[👤 User] --> Host[🖥️ MCP Host]
    Host --> C1[MCP Client A] --> S1[MCP Server A]
    Host --> C2[MCP Client B] --> S2[MCP Server B]
    Host --> C3[MCP Client C] --> S3[MCP Server C]
    
    subgraph "Popular Hosts"
        H1[Claude Desktop]
        H2[VS Code]
        H3[Cursor]
        H4[Cline]
        H5[Windsurf]
    end
```

## Pré-requisitos

- Um servidor MCP para conectar (consulte [Módulo 3.1 - Primeiro servidor](../01-first-server/README.md))
- O aplicativo host instalado no seu sistema
- Familiaridade básica com arquivos de configuração JSON

---

## 1. Claude Desktop

**Claude Desktop** é o aplicativo oficial para desktop da Anthropic, com suporte nativo a MCP.

### Instalar o Claude Desktop

1. Baixe o Claude Desktop em [claude.ai/download](https://claude.ai/download)
2. Instale e entre com sua conta da Anthropic

### Configurar o Claude Desktop

O Claude Desktop usa um arquivo de configuração JSON para definir servidores MCP.
Os caminhos e nomes de exemplo de servidor abaixo são espaços reservados; substitua-os por
comandos de servidores que você instalou. Revise cada comando antes de executá-lo.

**Localização do arquivo de configuração:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**Exemplo de configuração:**

```json
{
  "mcpServers": {
    "calculator": {
      "command": "python",
      "args": ["-m", "mcp_calculator_server"],
      "env": {
        "PYTHONPATH": "/path/to/your/server"
      }
    },
    "weather": {
      "command": "node",
      "args": ["/path/to/weather-server/build/index.js"]
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

### Opções de configuração

| Campo | Descrição | Exemplo |
|-------|-------------|---------|
| `command` | O executável a ser executado | `"python"`, `"node"`, `"npx"` |
| `args` | Argumentos da linha de comando | `["-m", "my_server"]` |
| `env` | Variáveis de ambiente | `{"API_KEY": "xxx"}` |
| `cwd` | Diretório de trabalho | `"/path/to/server"` |

> **Servidores remotos:** `claude_desktop_config.json` inicia servidores locais (stdio)
> . Para conectar o Claude Desktop a um servidor HTTP Streamable remoto, abra
> **Configurações → Conectores → Adicionar conector personalizado** e informe a
> `https://.../mcp` URL. Consulte [Conectar a servidores MCP remotos](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Testar sua configuração

1. Salve o arquivo de configuração
2. Reinicie o Claude Desktop completamente (encerre e abra novamente)
3. Abra uma nova conversa
4. Procure o ícone 🔌, que indica servidores conectados
5. Peça ao Claude para usar uma de suas ferramentas

### Solução de problemas do Claude Desktop

**O servidor não aparece:**
- Verifique a sintaxe do arquivo de configuração com um validador JSON
- Confirme se o caminho do comando está correto
- Verifique os logs do Claude Desktop: Ajuda → Mostrar logs

**O servidor trava ao iniciar:**
- Primeiro, teste o servidor manualmente no terminal
- Verifique se as variáveis de ambiente estão definidas corretamente
- Confirme se todas as dependências estão instaladas

---

## 2. VS Code com GitHub Copilot

O VS Code oferece suporte a MCP por meio das extensões do GitHub Copilot Chat.

### Pré-requisitos do VS Code

1. VS Code 1.99+ instalado
2. Extensão GitHub Copilot instalada
3. Extensão GitHub Copilot Chat instalada

### Configurar o VS Code

Para uma nova sessão do Copilot, siga a [lição do VS Code](../04-vscode/README.md)
e use a configuração nativa do Copilot. Os exemplos abaixo usam o formato
mais antigo, gerenciado pelo editor, para o harness Local descontinuado; as
entradas existentes elegíveis podem ser encaminhadas ao Copilot. Consulte a [referência de configuração](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
para ver os diferentes formatos e limitações.

**Configuração legada do espaço de trabalho** (`.vscode/mcp.json`):

```json
{
  "servers": {
    "my-calculator": {
      "type": "stdio",
      "command": "python",
      "args": ["-m", "mcp_calculator_server"]
    },
    "my-remote-server": {
      "type": "http",
      "url": "http://localhost:8080/mcp"
    }
  }
}
```

Use `"type": "http"` para servidores que usam o transporte HTTP Streamable, e `"type": "sse"` somente para servidores que ainda usam o transporte HTTP+SSE legado.

**Configuração legada do usuário:** as entradas de usuário gerenciadas pelo editor usam o mesmo
`servers` formato, por exemplo:

```json
{
  "servers": {
    "memory": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

Consulte [Usar servidores MCP no VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) para ver todas as opções.

### Usando MCP no VS Code

1. Abra uma sessão de chat e selecione **Copilot** como destino da sessão.
2. Selecione **Configurar ferramentas** na caixa de entrada do chat para ver as ferramentas MCP e ativá-las ou desativá-las
3. Use linguagem natural para invocar ferramentas: "Calcule 25 * vezes 48 usando a calculadora"

### Solução de problemas do VS Code

**Os servidores MCP não carregam:**
- Verifique o painel Saída → "MCP" para ver os logs de erro
- Recarregue a janela: Ctrl+Shift+P → "Developer: Reload Window"
- Verifique primeiro se o servidor funciona de forma independente

---

## 3. Cursor

**Cursor** é um editor de código com foco em IA e suporte integrado a MCP.

### Instalar o Cursor

1. Baixe o Cursor em [cursor.com](https://cursor.com)
2. Instale e entre na sua conta

### Configurar o Cursor

O Cursor usa um formato de configuração semelhante ao do Claude Desktop.

**Localização do arquivo de configuração:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**Exemplo de configuração:**

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/directory"]
    },
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${env:GITHUB_PAT}"
      }
    }
  }
}
```

A `github` entrada usa o servidor MCP remoto oficial do GitHub ([github/github-mcp-server](https://github.com/github/github-mcp-server)); o antigo `@modelcontextprotocol/server-github` pacote npm está arquivado e sem manutenção. `${env:GITHUB_PAT}` lê um token de acesso pessoal do GitHub do seu ambiente, portanto o token não fica armazenado no arquivo.

### Usando MCP no Cursor

1. Abra o chat de IA do Cursor (Ctrl+L / Cmd+L)
2. As ferramentas MCP aparecem automaticamente nas sugestões
3. Peça à IA para executar tarefas usando os servidores conectados

---

## 4. Cline

**Cline** é um agente de programação de código aberto que funciona como extensão do VS Code, plugin do JetBrains e ferramenta de linha de comando. Todos oferecem o mesmo suporte a MCP. As seções abaixo usam a CLI.

### Instalar o Cline

```bash
npm install -g cline
```

### Configurar o Cline

Primeiro, entre na conta ou configure um provedor de modelo:

```bash
cline auth
```

Adicione servidores MCP com o assistente interativo. Para um servidor stdio, tudo depois de `--` é o comando e seus argumentos; servidores remotos recebem um transporte e uma URL:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

O assistente precisa de um terminal interativo (TTY).

### Usando o Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

Consulte `cline --help` e [cline.bot](https://cline.bot) para ver todas as opções.

---

## 5. Windsurf

**Windsurf** é outro editor de código com IA e suporte a MCP.

### Configurar o Windsurf

O Windsurf agora faz parte do Devin Desktop, e sua configuração de MCP mudou. Os servidores MCP são configurados em um `mcp_config.json` arquivo, seja para um projeto (versionado no repositório) ou para seu usuário. Os locais e o formato do arquivo estão descritos na [documentação do MCP](https://docs.windsurf.com/windsurf/cascade/mcp). Há suporte aos transportes stdio, HTTP Streamable e SSE.

---

## Comparação dos tipos de transporte

Consulte a documentação atual do host para saber quais transportes e versões do protocolo
são compatíveis. O MCP define dois transportes padrão:

- **stdio** (entrada padrão/saída) conecta um host a um processo local iniciado por ele.
- **HTTP Streamable** pode conectar a um servidor local ou remoto (endpoint normalmente
  `/mcp`).

HTTP+SSE legado (`/sse`) está obsoleto. Alguns hosts ainda o aceitam para
servidores antigos, mas servidores novos devem usar HTTP Streamable.

---

## Solução de problemas comuns

### O servidor não inicia

1. **Primeiro, teste o servidor manualmente:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Verifique o caminho do comando:**
   - Use caminhos absolutos sempre que possível
   - Confirme se o executável está no PATH

3. **Verifique as dependências:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### O servidor se conecta, mas as ferramentas não funcionam

1. **Verifique os logs do servidor** - A maioria dos hosts oferece opções de registro em log
2. **Verifique o registro das ferramentas** - Use o MCP Inspector para testar
3. **Verifique as permissões** - Algumas ferramentas precisam de acesso a arquivos ou à/rede

### As variáveis de ambiente não são transmitidas

- Alguns hosts filtram variáveis de ambiente
- Use o campo de `env` configuração explicitamente
- Evite dados confidenciais em arquivos de configuração (use o gerenciamento de segredos)

---

## Práticas recomendadas de segurança

1. **Nunca inclua chaves de API** em arquivos de configuração
2. **Use variáveis de ambiente** para dados confidenciais
3. **Limite as permissões do servidor** ao mínimo necessário
4. **Revise o código do servidor** antes de conceder acesso ao seu sistema
5. **Use listas de permissões** para acesso ao sistema de arquivos e à rede

## Teste seus conhecimentos

Por que revisar um servidor antes de adicioná-lo a um host? As ferramentas do servidor podem acessar
arquivos ou redes usando as permissões concedidas na sua máquina.

## Resumo

Um host MCP se conecta a cada servidor por meio de um cliente. Escolha um transporte
compatível com ambos os lados e revise as permissões do servidor antes de se conectar.

---

## O que vem a seguir

Volte para [o caminho de aprendizado](../README.md#your-learning-path). Para materiais
relacionados, consulte [MCP Inspector](../13-mcp-inspector/README.md),
[seu primeiro servidor](../01-first-server/README.md), ou
[tópicos avançados](../../05-AdvancedTopics/README.md).

---

## Recursos adicionais

- [Documentação do MCP para Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [Usar servidores MCP no VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [Especificação MCP - Transportes](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Documentação do MCP para Cursor](https://cursor.com/docs/context/mcp)
- [Registro oficial de servidores MCP](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->