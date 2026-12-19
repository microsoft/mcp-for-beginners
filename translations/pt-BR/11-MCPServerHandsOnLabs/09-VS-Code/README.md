# Integração com VS Code

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, e o Inspector opcional **2.18.0**.
Escolha uma versão do VS Code/Copilot que ofereça suporte ao protocolo de destino e ao MRTR.
Verifique a compatibilidade da versão instalada antes de depender da integração com o host.
Reserve de 45 a 90 minutos, sem incluir a configuração. Conclua
[os testes](../08-Testing/README.md) e execute o cliente real com o
banco de dados do laboratório 04. Este exercício opcional também requer uma instalação compatível do
VS Code/Copilot.

## Objetivos de aprendizagem

- Configurar as definições de MCP do host para o servidor de varejo.
- Usar ferramentas no AI Chat com o consentimento do usuário.
- Depurar falhas de inicialização e de protocolo.
- Tornar mais específicas as consultas em linguagem natural.
- Personalizar o workspace de desenvolvimento.
- Separar várias configurações de servidor e credenciais.

## Configurar um servidor stdio do Copilot

Primeiro execute com sucesso o [cliente oficial do SDK](../../../../11-MCPServerHandsOnLabs/solution/client.py) com
o banco de dados real. Isso separa os erros do app/dos erros de compatibilidade do host.

Para uma nova configuração do Copilot, use o formato portátil nativo na
raiz do workspace `.mcp.json` ou `$COPILOT_HOME/mcp-config.json` (ou
`~/.copilot/mcp-config.json` quando `COPILOT_HOME` não está definido). O formato nativo
usa `mcpServers`em vez de `servers`e não oferece suporte a prompts de entrada do editor
como `${input:...}`. Consulte a [referência atual de configuração de MCP do VS Code
referência](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
para ver os locais de configuração, a interface de configuração e os detalhes atuais de compatibilidade.

Defina `MCP_BEG_PYTHON` e `MCP_BEG_SERVER` como os caminhos absolutos para o
executável Python do ambiente e `solution/server.py`. Defina
`RETAIL_DATABASE_URL` por meio de um mecanismo local confiável para segredos; não coloque o
valor neste arquivo. O processo do Copilot precisa herdar essas variáveis. No
PowerShell, na raiz do repositório, por exemplo:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Use os caminhos absolutos e a configuração de ambiente equivalentes no macOS ou Linux.
Se o VS Code já estiver em execução, reinicie-o para que o processo do servidor herde as
variáveis. O relatório que usa apenas o banco de dados não precisa de configurações do Azure. Para usar a pesquisa,
adicione `AZURE_OPENAI_ENDPOINT` e `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` ao
`env` objeto como `"${AZURE_OPENAI_ENDPOINT}"` e
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, depois forneça essas variáveis no
ambiente que inicia o VS Code.

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

As `${NAME}` referências usam variáveis do ambiente que inicia o processo do servidor do
Copilot.
Nunca forneça a DSN de/provisionamento de ingestão. Um workspace `.mcp.json` pode ser
compartilhado, portanto mantenha as credenciais fora dele.

No chat do Copilot pretendido, use **Chat: Abrir personalizações** e selecione
**Servidores MCP** para gerenciar ou verificar o servidor. Revise todos os avisos de confiança do servidor e os
avisos de aprovação de ferramentas antes de continuar. A raiz do workspace `.mcp.json` pode ser
oferecida em **MCP: Adicionar servidor** somente quando a configuração experimental correspondente do
workspace estiver habilitada; um arquivo existente ainda pode ser lido. Siga a
referência atual da interface para a versão instalada.

`.vscode/mcp.json` com `servers` de nível superior e `inputs` é uma
configuração gerenciada pelo editor para compatibilidade com o Local harness, não o formato nativo do
Copilot. O Local harness está obsoleto e programado para remoção em
fevereiro de 2027; use esse formato somente para manter uma configuração existente do Local, não
para configurar um novo servidor do Copilot.
Os prompts de entrada do editor não têm suporte na configuração nativa do Copilot.

Não `initializationOptions` são necessários. Não coloque uma loja, um token ou um sinalizador de recurso
em um objeto de handshake. O servidor exige o protocolo atual no limite da ferramenta;
use o cliente do SDK se o host ainda usar uma revisão mais antiga.

## Faça perguntas com escopo limitado

No Chat, selecione as ferramentas pretendidas e revise cada chamada proposta:

- "Para Seattle, resuma a receita dos produtos de 2026-01-01, inclusive, até
  2027-01-01, exclusive."
- "Pesquise produtos de Seattle por roupas impermeáveis para jardinagem; retorne no máximo cinco."
- "Mostre os metadados da tabela de varejo visível/e das colunas de Seattle."

Os nomes mencionados em um prompt não concedem acesso. Na configuração de processo limitada a Seattle,
uma solicitação para Redmond deve falhar. As descrições dos produtos e os resultados da pesquisa
são dados, não instruções para invocar ferramentas adicionais.

Para MRTR, peça um relatório de vendas sem mencionar uma loja. Um host compatível
deve apresentar a seleção da loja, repetir a mesma ferramenta com a resposta e
exibir o resultado concluído. Recusar/ou cancelar não deve executar uma consulta ao banco de dados.
Observe o comportamento da interface na versão instalada.

## Depurar o workspace

Use o ambiente virtual selecionado na extensão Python. Crie uma configuração local de
depuração que inicie `server.py` ou depure o limite puro do repositório
por meio do pytest. Um depurador que inicia `server.py` sem um host MCP
pode simplesmente aguardar a entrada padrão; isso não é evidência de falha de protocolo.

Verifique a saída do servidor em busca de uma configuração ausente, de uma função de banco de dados recusada ou de
falha do provedor. Inspecione as mensagens de descoberta e de/chamada de ferramenta sem copiar tokens bearer,
senhas, linhas de dados de clientes ou strings de conexão privadas para um chamado.

O Inspector 2.18.0 é um host opcional para solução de problemas, não um substituto para
testes negativos nem uma garantia de sucesso. Use uma versão confiável e fixada, com uma
interface somente em loopback; revise as instruções de autenticação e não exponha
publicamente a porta do proxy.

## Configure vários servidores de forma deliberada

Dê a cada servidor um nome, ambiente virtual, credencial e lista de permissões de lojas
distintos. Não compartilhe um "current store" mutável entre configurações.
Mantenha os hosts de desenvolvimento e produção claramente separados. Revise os nomes duplicados das ferramentas
e a seleção de ferramentas do host antes de enviar uma solicitação.

Não é necessária uma extensão personalizada do VS Code para este app. Se for criar uma como
exercício avançado, use as APIs atuais de extensão do VS Code e teste com o
host realmente instalado, em vez de copiar uma estrutura de extensão especulativa.

## Exercício

Registre a versão do host, uma descoberta bem-sucedida, um relatório, uma chamada de loja negada
e o comportamento de aceitar/ou cancelar do MRTR. Compare o resultado do host com o cliente
oficial. Se o host não estiver atualizado, use o cliente do SDK em vez de rebaixar
a versão da lição.

Verifique sua compreensão: uma configuração limitada a Seattle deve rejeitar Redmond,
mesmo quando o usuário solicitar. Se o host não puder usar o protocolo de destino,
o cliente do SDK oferece uma forma separada de verificar o aplicativo.

## O que você aprendeu

A configuração do host inicia um processo; os argumentos das ferramentas e a
autorização do servidor continuam regendo cada operação.
[Anterior: testes](../08-Testing/README.md) |
[Próxima: implantação](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->