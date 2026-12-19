# Configurar clientes de anfitriões MCP populares

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Iniciante; opcional. **Estimativa de duração:** 45–90 minutos, sem contar a
configuração. **Pré-requisito:** [O seu primeiro servidor](../01-first-server/README.md).

**Percurso opcional:** A partir de [o seu primeiro servidor](../01-first-server/README.md);
e, em seguida, regresse ao [percurso de aprendizagem](../README.md#your-learning-path).

> [!NOTE]
> Os exemplos HTTP deste guia utilizam o transporte **Streamable HTTP** servido em
> do servidor `/mcp` endpoint (por exemplo `http://localhost:8080/mcp`). O
> transporte HTTP+SSE mais antigo (`/sse` endpoint) foi descontinuado na especificação MCP
> `2025-03-26`; utilize-o apenas com servidores legados que ainda não tenham migrado.
> Os `localhost` exemplos são apenas locais. Os servidores remotos necessitam de HTTPS e de
> autenticação e autorização adequadas.

Este guia explica como configurar e utilizar servidores MCP com aplicações de anfitrião de IA populares.
Cada anfitrião tem a sua própria forma de configuração. Consulte a respetiva
documentação para verificar o suporte à revisão do protocolo e às funcionalidades do servidor.

## O que vai aprender

Identificar um anfitrião e os respetivos clientes MCP, escolher uma ligação local ou HTTP e
analisar as permissões necessárias ao servidor antes de estabelecer a ligação.

## O que é um anfitrião MCP?

Um **anfitrião MCP** é uma aplicação de IA que cria um cliente MCP para cada
servidor a que se liga. O anfitrião é a interface que utiliza; os clientes
trocam mensagens com os servidores, que fornecem ferramentas e dados.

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

- Um servidor MCP a que se possa ligar (consulte [Módulo 3.1 - Primeiro servidor](../01-first-server/README.md))
- A aplicação de anfitrião instalada no seu sistema
- Conhecimentos básicos sobre ficheiros de configuração JSON

---

## 1. Claude Desktop

**Claude Desktop** é a aplicação oficial para computador da Anthropic, com suporte nativo para MCP.

### Instalar o Claude Desktop

1. Transfira o Claude Desktop em [claude.ai/transferir](https://claude.ai/download)
2. Instale a aplicação e inicie sessão com a sua conta Anthropic

### Configurar o Claude Desktop

O Claude Desktop utiliza um ficheiro de configuração JSON para definir servidores MCP.
Os caminhos e os nomes de servidor de exemplo abaixo são marcadores de posição; substitua-os por
comandos relativos aos servidores que instalou. Reveja cada comando antes de o executar.

**Localização do ficheiro de configuração:**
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
| `command` | O executável a executar | `"python"`, `"node"`, `"npx"` |
| `args` | Argumentos da linha de comandos | `["-m", "my_server"]` |
| `env` | Variáveis de ambiente | `{"API_KEY": "xxx"}` |
| `cwd` | Diretório de trabalho | `"/path/to/server"` |

> **Servidores remotos:** `claude_desktop_config.json` inicia servidores locais (stdio)
> . Para ligar o Claude Desktop a um servidor Streamable HTTP remoto, abra
> **Definições → Conectores → Adicionar conector personalizado** e introduza o
> `https://.../mcp` URL do servidor. Consulte [Ligar a servidores MCP remotos](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Testar a configuração

1. Guarde o ficheiro de configuração
2. Reinicie completamente o Claude Desktop (saia da aplicação e volte a abri-la)
3. Abra uma nova conversa
4. Procure o ícone 🔌 que indica os servidores ligados
5. Peça ao Claude para utilizar uma das suas ferramentas

### Resolução de problemas do Claude Desktop

**O servidor não aparece:**
- Verifique a sintaxe do ficheiro de configuração com um validador JSON
- Confirme que o caminho do comando está correto
- Consulte os registos do Claude Desktop: Ajuda → Mostrar registos

**O servidor falha ao iniciar:**
- Comece por testar o servidor manualmente no terminal
- Verifique se as variáveis de ambiente estão definidas corretamente
- Confirme que todas as dependências estão instaladas

---

## 2. VS Code com GitHub Copilot

O VS Code suporta MCP através das extensões do GitHub Copilot Chat.

### Pré-requisitos do VS Code

1. VS Code 1.99+ instalado
2. Extensão GitHub Copilot instalada
3. Extensão GitHub Copilot Chat instalada

### Configurar o VS Code

Para uma nova sessão do Copilot, siga a [lição do VS Code](../04-vscode/README.md)
e utilize a configuração nativa do Copilot. Os exemplos abaixo utilizam o formato antigo
gerido pelo editor, relativo ao Local harness descontinuado; as entradas existentes elegíveis
podem ser encaminhadas para o Copilot. Consulte a [referência de configuração](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
para conhecer os diferentes formatos e limitações.

**Configuração legada da área de trabalho** (`.vscode/mcp.json`):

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

Utilize `"type": "http"` para servidores que utilizam o transporte Streamable HTTP e `"type": "sse"` apenas para servidores que ainda utilizam o transporte HTTP+SSE legado.

**Configuração legada do utilizador:** as entradas de utilizador geridas pelo editor utilizam o mesmo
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

Consulte [Utilizar servidores MCP no VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) para ver todas as opções.

### Utilizar MCP no VS Code

1. Abra uma sessão de chat e selecione **Copilot** como destino da sessão.
2. Selecione **Configurar ferramentas** na caixa de entrada do chat para ver as ferramentas MCP e ativá-las ou desativá-las
3. Utilize linguagem natural para invocar ferramentas: «Calcule 25 * 48 com a calculadora»

### Resolução de problemas do VS Code

**Os servidores MCP não carregam:**
- Verifique o painel Saída → «MCP» para consultar os registos de erros
- Recarregue a janela: Ctrl+Shift+P → «Developer: Reload Window»
- Verifique primeiro se o servidor funciona de forma independente

---

## 3. Cursor

**Cursor** é um editor de código orientado para IA com suporte MCP integrado.

### Instalar o Cursor

1. Transfira o Cursor em [cursor.com](https://cursor.com)
2. Instale a aplicação e inicie sessão

### Configurar o Cursor

O Cursor utiliza um formato de configuração semelhante ao do Claude Desktop.

**Localização do ficheiro de configuração:**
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

A entrada `github` utiliza o servidor MCP remoto oficial do GitHub ([github/github-mcp-server](https://github.com/github/github-mcp-server)); o antigo `@modelcontextprotocol/server-github` pacote npm foi arquivado e já não é mantido. `${env:GITHUB_PAT}` lê um token de acesso pessoal do GitHub a partir do ambiente, pelo que o token não fica guardado no ficheiro.

### Utilizar MCP no Cursor

1. Abra o chat de IA do Cursor (Ctrl+L / Cmd+L)
2. As ferramentas MCP aparecem automaticamente nas sugestões
3. Peça à IA que execute tarefas utilizando os servidores ligados

---

## 4. Cline

**Cline** é um agente de programação de código aberto que funciona como extensão do VS Code, plugin do JetBrains e ferramenta de linha de comandos. Todos oferecem o mesmo suporte MCP. As secções abaixo utilizam a CLI.

### Instalar o Cline

```bash
npm install -g cline
```

### Configurar o Cline

Comece por iniciar sessão ou configurar um fornecedor de modelos:

```bash
cline auth
```

Adicione servidores MCP com o assistente interativo. Para um servidor stdio, tudo o que vem depois de `--` corresponde ao comando e aos respetivos argumentos; os servidores remotos recebem um transporte e um URL:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

O assistente necessita de um terminal interativo (TTY).

### Utilizar o Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

Consulte `cline --help` e [cline.bot](https://cline.bot) para ver todas as opções.

---

## 5. Windsurf

**Windsurf** é outro editor de código com tecnologia de IA e suporte MCP.

### Configurar o Windsurf

O Windsurf faz agora parte do Devin Desktop e a configuração MCP foi alterada. Os servidores MCP são configurados num `mcp_config.json` ficheiro, quer ao nível do projeto (registado no repositório) quer ao nível do utilizador. As localizações e o formato do ficheiro são descritos na [documentação MCP](https://docs.windsurf.com/windsurf/cascade/mcp). Suporta os transportes stdio, Streamable HTTP e SSE.

---

## Comparação dos tipos de transporte

Consulte a documentação atual do anfitrião para verificar os transportes e as
versões do protocolo suportados. O MCP define dois transportes padrão:

- **stdio** (entrada padrão/saída) liga um anfitrião a um processo local que este inicia.
- **Streamable HTTP** permite ligar a um servidor local ou remoto (o endpoint normalmente
  `/mcp`).

HTTP+SSE legado (`/sse`) está descontinuado. Alguns anfitriões ainda o aceitam para servidores mais antigos,
mas os servidores novos devem utilizar Streamable HTTP.

---

## Resolução de problemas comuns

### O servidor não inicia

1. **Comece por testar o servidor manualmente:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Verifique o caminho do comando:**
   - Utilize caminhos absolutos sempre que possível
   - Confirme que o executável está no PATH

3. **Verifique as dependências:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### O servidor liga-se, mas as ferramentas não funcionam

1. **Verifique os registos do servidor** - A maioria dos anfitriões tem opções de registo
2. **Verifique o registo das ferramentas** - Utilize o MCP Inspector para testar
3. **Verifique as permissões** - Algumas ferramentas necessitam de acesso a ficheiros ou à/rede

### As variáveis de ambiente não são transmitidas

- Alguns anfitriões filtram as variáveis de ambiente
- Utilize o campo de configuração `env` explicitamente
- Evite dados sensíveis nos ficheiros de configuração (utilize a gestão de segredos)

---

## Práticas recomendadas de segurança

1. **Nunca inclua chaves de API** em ficheiros de configuração
2. **Utilize variáveis de ambiente** para dados sensíveis
3. **Limite as permissões do servidor** ao estritamente necessário
4. **Reveja o código do servidor** antes de lhe conceder acesso ao seu sistema
5. **Utilize listas de permissões** para o acesso ao sistema de ficheiros e à rede

## Verifique o que aprendeu

Por que motivo deve rever um servidor antes de o adicionar a um anfitrião? As ferramentas do servidor podem aceder a
ficheiros ou redes com as permissões concedidas no seu computador.

## Resumo

Um anfitrião MCP liga-se a cada servidor através de um cliente. Escolha um transporte
suportado por ambos e reveja as permissões do servidor antes de estabelecer a ligação.

---

## O que se segue

Regresse ao [percurso de aprendizagem](../README.md#your-learning-path). Para consultar conteúdos relacionados,
veja o [MCP Inspector](../13-mcp-inspector/README.md),
[o seu primeiro servidor](../01-first-server/README.md), ou os
[tópicos avançados](../../05-AdvancedTopics/README.md).

---

## Recursos adicionais

- [Documentação MCP do Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [Utilizar servidores MCP no VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [Especificação MCP - Transportes](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Documentação MCP do Cursor](https://cursor.com/docs/context/mcp)
- [Registo oficial de servidores MCP](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->