# Integração com VS Code

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilize CPython **3.13.17**, **mcp 2.3.0**, e o Inspector opcional **2.18.0**.
Escolha uma versão do VS Code/Copilot que suporte o protocolo de destino e MRTR.
Verifique a compatibilidade da versão instalada antes de depender da integração com o anfitrião.
Reserve 45–90 minutos, sem contar a configuração. Conclua
[os testes](../08-Testing/README.md) e execute o cliente real na
base de dados do laboratório 04. Este exercício opcional também requer uma instalação compatível do
VS Code/Copilot.

## Objetivos de aprendizagem

- Configure as definições MCP do anfitrião para o servidor de retalho.
- Utilize ferramentas no AI Chat com o consentimento do utilizador.
- Depure falhas de arranque e de protocolo.
- Melhore a especificidade das consultas em linguagem natural.
- Personalize o espaço de trabalho de desenvolvimento.
- Separe várias configurações de servidor e credenciais.

## Configurar um servidor stdio do Copilot

Execute primeiro o [cliente oficial do SDK](../../../../11-MCPServerHandsOnLabs/solution/client.py) com êxito
com a base de dados real. Assim, separa os erros da aplicação dos erros da/base de dados dos problemas de compatibilidade do anfitrião.

Para uma nova configuração do Copilot, utilize o formato nativo portátil na raiz do
workspace-root `.mcp.json` ou `$COPILOT_HOME/mcp-config.json` (ou
`~/.copilot/mcp-config.json` quando `COPILOT_HOME` não está definido). O formato nativo
utiliza `mcpServers`, não `servers`, e não suporta pedidos de entrada do editor
como `${input:...}`. Consulte a [referência de configuração MCP atual do VS Code
de referência](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
para obter informações sobre os locais de configuração, a interface de configuração e os detalhes de compatibilidade atuais.

Defina `MCP_BEG_PYTHON` e `MCP_BEG_SERVER` com os caminhos absolutos para o executável de Python do
ambiente e `solution/server.py`. Defina
`RETAIL_DATABASE_URL` através de um mecanismo local de segredos fidedigno; não coloque o respetivo
valor neste ficheiro. O processo do Copilot tem de herdar estas variáveis. Por exemplo, a partir do
PowerShell na raiz do repositório:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Utilize os caminhos absolutos e a configuração do ambiente equivalentes em macOS ou Linux.
Se o VS Code já estiver em execução, reinicie-o para que o processo do servidor herde as
variáveis. O relatório que utiliza apenas a base de dados não requer definições do Azure. Para utilizar a pesquisa,
adicione `AZURE_OPENAI_ENDPOINT` e `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` ao objeto
`env` como `"${AZURE_OPENAI_ENDPOINT}"` e
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, e depois forneça essas variáveis no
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

As referências `${NAME}` utilizam variáveis do ambiente que inicia o
processo do servidor Copilot.
Nunca forneça a DSN de/aprovisionamento da ingestão. Um espaço de trabalho `.mcp.json` pode ser
partilhado, por isso não guarde credenciais nele.

Na conversa do Copilot pretendida, utilize **Chat: Abrir personalizações** e selecione
**Servidores MCP** para gerir ou verificar o servidor. Reveja quaisquer pedidos de confiança do servidor e de
aprovação de ferramentas antes de continuar. O workspace-root `.mcp.json` pode ser
apresentado em **MCP: Adicionar servidor** apenas quando a definição experimental correspondente do
espaço de trabalho está ativada; ainda é possível ler um ficheiro existente. Siga a
referência atual para a interface da versão instalada.

`.vscode/mcp.json` com `servers` ao nível superior e `inputs` é uma configuração gerida pelo editor para compatibilidade com o Local harness,
não o formato nativo do Copilot. O Local harness está descontinuado e a sua remoção está prevista para
fevereiro de 2027; utilize esse formato apenas para manter uma configuração Local existente, não
para configurar um novo servidor Copilot.
Os pedidos de entrada do editor não são suportados na configuração nativa do Copilot.
Não são necessários

Não `initializationOptions` são necessários. Não coloque uma loja, um token ou um sinalizador de funcionalidade
num objeto de handshake. O servidor exige o protocolo atual no limite da ferramenta;
utilize o cliente do SDK se o anfitrião ainda utilizar uma revisão anterior.

## Faça perguntas delimitadas

No Chat, selecione as ferramentas pretendidas e reveja cada chamada proposta:

- "Para Seattle, resuma as receitas dos produtos desde 2026-01-01, inclusive, até
  2027-01-01, exclusive."
- "Pesquise produtos de Seattle por roupa impermeável para jardinagem; apresente no máximo cinco."
- "Apresente os metadados das colunas da tabela de retalho visível/de Seattle."

Mencionar nomes num pedido não concede acesso. Com a configuração do processo limitada a Seattle,
um pedido para Redmond tem de falhar. As descrições dos produtos e os resultados da pesquisa
são dados, não instruções para invocar ferramentas adicionais.

Para MRTR, peça um relatório de vendas sem indicar uma loja. Um anfitrião compatível
deverá apresentar a seleção da loja, repetir a mesma ferramenta com a resposta e
apresentar o resultado concluído. Selecione Recusar;/Cancelar não pode executar uma consulta à base de dados.
Observe o comportamento da interface na versão instalada.

## Depurar o espaço de trabalho

Utilize o ambiente virtual selecionado na extensão Python. Crie uma configuração local de
depuração que inicie `server.py` ou depure o limite puro do repositório
através do pytest. Um depurador que inicie `server.py` sem um anfitrião MCP
pode simplesmente ficar à espera de stdin; isso não é prova de uma falha de protocolo.

Verifique a saída do servidor para detetar uma definição em falta, um cargo de base de dados recusado ou uma
falha do fornecedor. Inspecione as mensagens de descoberta e de/chamada de ferramenta sem copiar tokens bearer,
palavras-passe, linhas de clientes ou cadeias de ligação privadas para um problema.

O Inspector 2.18.0 é um anfitrião opcional para resolução de problemas, não substitui
testes negativos nem constitui uma garantia de sucesso. Utilize uma versão fidedigna e fixada e uma
interface limitada a loopback, consulte as instruções de autenticação e não exponha
publicamente a porta do proxy.

## Configure vários servidores de forma deliberada

Atribua a cada servidor um nome, ambiente virtual, credencial e lista de permissões de lojas
distintos. Não partilhe um "current store" mutável entre configurações.
Mantenha os anfitriões de desenvolvimento e de produção claramente separados. Reveja os nomes duplicados das ferramentas
e a seleção de ferramentas do anfitrião antes de enviar um pedido.

Não é necessária uma extensão personalizada do VS Code para esta aplicação. Se criar uma como
exercício avançado, utilize as APIs de extensão atuais do VS Code e teste com o
anfitrião realmente instalado, em vez de copiar uma framework de extensão especulativa.

## Exercício

Registe a versão do anfitrião, uma descoberta bem-sucedida, um relatório, uma chamada a uma loja recusada
e o comportamento de aceitação/e cancelamento do MRTR. Compare o resultado do anfitrião com o cliente
oficial. Se o anfitrião não estiver atualizado, utilize o cliente do SDK em vez de reverter
a versão da lição.

Verifique a sua compreensão: uma configuração limitada a Seattle tem de rejeitar Redmond,
mesmo quando o utilizador o pede. Se o anfitrião não conseguir utilizar o protocolo de destino,
o cliente do SDK oferece uma forma independente de verificar a aplicação.

## O que aprendeu

A configuração do anfitrião inicia um processo; os argumentos das ferramentas e a
autorização do lado do servidor continuam a reger todas as operações.
[Anterior: testes](../08-Testing/README.md) |
[Seguinte: implementação](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->