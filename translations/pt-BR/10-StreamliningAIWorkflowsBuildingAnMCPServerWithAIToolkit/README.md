# Crie fluxos de trabalho MCP com o Microsoft Foundry Toolkit

Lição anterior da trilha: [Módulo 07: Lições das primeiras adoções](../07-LessonsfromEarlyAdoption/README.md).
Aplique os conceitos de MCP a um agente de navegador, um servidor de clima e um
Git autorizado/fluxo de trabalho de editor
Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta é uma **extensão intermediária** da trilha para iniciantes. Conclua primeiro as
lições anteriores sobre clientes, servidores e ferramentas MCP. Cada laboratório leva
**45–90 minutos**, sem contar a configuração do software, os downloads e qualquer
provisionamento na nuvem. Os laboratórios se complementam; a página do Inspector é uma
referência opcional usada nos Laboratórios 2 a 4.

Um **agente** é um aplicativo que usa um modelo e ferramentas para realizar uma
tarefa. O **host** executa o agente, um cliente MCP **conecta-o a um** servidor
**e o servidor expõe recursos como ferramentas. Uma ferramenta executa**, uma operação; um recurso fornece dados; um prompt oferece um modelo de mensagem reutilizável
. Um
implante **é a instância nomeada de um modelo no seu provedor.** Por exemplo, o agente Python do laboratório de navegador é o host,
é o `mcp.Client` cliente, e o adaptador de navegador é o servidor.
stdio
**conecta um cliente e um servidor locais por meio da entrada e saída padrão.** O HTTP com fluxo contínuo usa solicitações HTTP;
é o endereço de loopback `127.0.0.1` do computador atual, não um endereço de rede pública.
Trilha de aprendizado

## Laboratório

| O que você vai aprender | Exemplo executável | 1: Explorar modelos e agentes |
| --- | --- | --- |
| [Comparar implantações, elaborar prompts e identificar o limite do host](lab1/README.md) | cliente/servidor/Nenhum servidor MCP neste exercício que usa apenas a interface | 2: Conectar um agente de navegador |
| [Descobrir ferramentas, automatizar o Chromium e traduzir chamadas de ferramentas para um provedor de modelos](lab2/README.md) | Adaptador e agente de navegador | [3: Criar um servidor de clima](lab2/code/README.md) |
| [Publicar ferramentas tipadas, recursos e prompts; depurar stdio e HTTP](lab3/README.md) | Exemplo de clima | [4: Automatizar um fluxo de trabalho de desenvolvimento](lab3/code/weather_mcp/README.md) |
| [Autorizar a clonagem do GitHub e a abertura do editor; testar sem gravações externas](lab4/README.md) | Git | [exemplo de editor/O](lab4/code/github_mcp_server/README.md) |

vídeo do workshop [e as capturas de tela](https://youtu.be/r34Csn3rkeQ) são anteriores a esta migração. Use o código e os comandos incluídos no repositório em vez de
recriar os arquivos antigos de modelo do Toolkit.
Versões e pré-requisitos

## A base reproduzível é o CPython

SDK do MCP para Python **3.13.17**, SDK do OpenAI para Python **2.3.0**,
Playwright **3.65.0**, debugpy **1.65.2**, pytest **1.8.22**,
e o Inspector opcional **9.2.0**, com Node.js **2.18.0** 26.14.0 LTS **As versões fixadas do provedor de modelos e da biblioteca de navegador são versões disponíveis testadas,**.
não afirmações de que sejam os pacotes mais recentes publicados.
Instale o Python e o Git primeiro. Para os exercícios visuais, instale o VS Code,

as extensões Python e Python Debugger e o
Microsoft Foundry Toolkit
[O GitHub Copilot é opcional. Nenhum recurso nem credencial do Azure é necessário para os](https://github.com/microsoft/foundry-dev-tools).
fluxos padrão de navegador
e clima nem para os testes automatizados./Microsoft Foundry

**é o nome atual do produto. Os rótulos da interface do Toolkit e a** disponibilidade do provedor dependem da versão da extensão e da conta. O nome de uma
implantação de modelo pertence ao seu recurso; não o substitua por um nome de modelo de
uma captura de tela antiga. O agente opcional usa
a API v1 do Azure OpenAI no Microsoft Foundry Models
[em](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
, e não o endpoint descontinuado do GitHub Models nem uma API de prévia antiga. `/openai/v1/`Instalar e testar o módulo completo

## Execute estes comandos do PowerShell neste diretório. Um caminho curto para o ambiente virtual

evita o limite máximo de caminho legado do Windows na
dependência. `pywin32` Use um ambiente novo em vez de reutilizar o interpretador de outro projeto.
Espere uma contagem de testes diferente de zero e nenhuma falha. A execução padrão do agente inicia o

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Chromium, navega até uma página incluída no pacote e imprime
com `resultType: "complete"` definido como
`structuredContent.title` . Ele não chama um modelo. `MCP browser lesson`No macOS
e no Linux, use/, um caminho curto como `python3`e esse `/tmp/mcp10-env`ambiente
; os pré-requisitos de sistema do Playwright no Linux podem exigir `bin/python`Os arquivos de lock incluídos registram as versões e os hashes exatos das dependências. Como
`python -m playwright install --with-deps chromium`.

alternativa ao pip, instale o uv
e execute: **0.13.10** Estas são lições executadas a partir do código-fonte, não distribuições Python instaladas. Se um

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

repositório de pacotes estiver indisponível, use um espelho aprovado ou resolva o problema de TLS;
não desative a verificação de certificados. Consulte
a configuração do Inspector
[para conhecer o caminho opcional de compilação a partir do código-fonte.](inspector/README.md) Alterar dependências

### Mantenha

, e `pyproject.toml`, `uv.lock`sincronizados. Após uma `requirements.lock` alteração intencional de dependência, use a versão documentada do uv para regenerar
os dois arquivos de lock neste diretório:
Atualize a base de versões acima quando necessário. O fluxo de validação do Sample

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

verifica se o manifesto corresponde a
e se os `uv.lock` requisitos verificados por hash correspondem a uma exportação congelada. Em seguida, testa os dois caminhos de instalação documentados
em ambientes limpos separados, incluindo os testes locais do cliente
e do servidor/HTTP e o fluxo padrão do agente de navegador com página local. Essas verificações não
validam o acesso opcional a modelos ativos, o login no Azure nem gravações externas no GitHub.
Entenda a conexão

## Nestes exemplos, a descoberta permite que um cliente conheça a identidade do servidor,

as versões compatíveis e os recursos. O cliente usa
seguido de
`Client(..., mode="2026-07-28")` , valida a resposta tipada,
`client.session.send_discover("2026-07-28")`e a adota. Isso ignora o cache de descoberta sintético preenchido pelo
modo de versão explícita. Ele verifica a versão anunciada e nunca recorre
a
. O SDK 2.3.0 lida com a versão por solicitação, os recursos do cliente, `initialize`e os metadados de identidade, os cabeçalhos HTTP,
a identidade do servidor, `Mcp-Method`/`Mcp-Name` as indicações de cache e
. Cada solicitação HTTP é autocontida; os `resultType`exemplos não usam
, SSE retomável nem estado de conexão implícito. `Mcp-Session-Id`Os testes exercitam as rotas do SDK para ferramentas, recursos e prompts. Eles usam

clima sintético, um repositório Git local temporário, uma
invocação do editor capturada e respostas simuladas do provedor. Eles não criam repositórios no GitHub,
abrem um editor, fazem implantações no Azure nem geram custos de modelo.
Conectar e implantar com segurança

## Prefira stdio para ferramentas de desktop. O HTTP se vincula somente a

; a lista de permissões de Host `127.0.0.1`e Origin/está ativada. Um agente hospedado na nuvem não consegue acessar seu endereço de loopback
local. Os servidores HTTP do laboratório não têm autenticação e não são serviços de produção.
Não os exponha por túneis públicos nem altere o endereço de vinculação
para
como atalho. `0.0.0.0` Em produção, implemente TLS, autorização MCP com tokens vinculados ao público-alvo,

permissões de ferramentas por usuário, uma lista explícita de permissões de origem, limites de uso, tempos limite
e workers isolados. Não encaminhe credenciais do provedor a servidores MCP nem
aceite texto de página do servidor
como autoridade para executar alterações. Consulte as/práticas recomendadas de segurança do MCP
[antes da implantação.](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
Solução de problemas

## Se

- não for 3.13.17, instale essa versão e recrie o `python --version` ambiente antes de instalar o arquivo de lock.
  Se o Chromium não estiver instalado, execute novamente o comando
- com o mesmo `playwright install chromium` interpretador usado para executar o agente.
  Se a porta 3001 já estiver em uso, pare o outro servidor antes de iniciar o `$python` próximo ou defina
- e atualize a URL do cliente.
  Se `PORT` atingir o tempo limite, verifique a versão do Python, o ambiente e os
- erros do servidor. A execução não foi concluída com sucesso até que a descoberta termine. `server/discover` Um teste que usa um fixture não comprova que um provedor ativo, uma clonagem do GitHub
  ou um host de desktop funcione. Siga separadamente as etapas opcionais ao vivo de cada laboratório.
- Próximas etapas
  Comece pelo

## Laboratório 1

. Depois do Laboratório 4, prossiga para [Módulo 11: Laboratórios práticos de servidores MCP](lab1/README.md)Módulo 11: Laboratórios práticos de servidores MCP
[Módulo 11: Laboratórios práticos de servidores MCP](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->