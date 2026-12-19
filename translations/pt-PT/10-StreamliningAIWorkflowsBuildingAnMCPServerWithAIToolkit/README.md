# Criar fluxos de trabalho MCP com o Microsoft Foundry Toolkit

Lição anterior do percurso: [Módulo 07: Lições da adoção inicial](../07-LessonsfromEarlyAdoption/README.md).
Aplique os conceitos MCP a um agente de browser, um servidor meteorológico e um
Git autorizado/fluxo de trabalho do editor.
Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta é uma **intermédia** extensão do percurso para principiantes. Conclua as
lições anteriores sobre clientes, servidores e ferramentas MCP. Cada laboratório demora
**45–90 minutos**, sem contar com a instalação do software, as transferências e o aprovisionamento
de recursos na cloud. Os laboratórios complementam-se; a página do Inspector é uma
referência opcional utilizada nos Laboratórios 2–4.

Um **agente** é uma aplicação que utiliza um modelo e ferramentas para realizar uma
tarefa. O **anfitrião** executa o agente, um cliente MCP **liga-o** a um
**servidor**, e o servidor expõe funcionalidades como ferramentas. Uma ferramenta executa
uma operação; um recurso fornece dados; uma solicitação fornece um modelo de mensagem reutilizável
. Uma **implementação** é uma instância de um modelo com o nome atribuído pelo seu fornecedor.
Por exemplo, no laboratório do browser, o agente Python é o anfitrião, `mcp.Client` é o
cliente e o adaptador do browser é o servidor.
**stdio** liga um cliente e um servidor locais através da entrada e saída padrão.
O Streamable HTTP utiliza pedidos HTTP; `127.0.0.1` é o endereço de loopback do computador atual, não um endereço de rede público.
(este fragmento não tem texto traduzível)

## Percurso de aprendizagem

| Laboratório | O que vai aprender | Exemplo executável |
| --- | --- | --- |
| [1: Explorar modelos e agentes](lab1/README.md) | Comparar implementações, conceber solicitações e identificar os limites do anfitrião/cliente/servidor | Sem servidor MCP neste exercício que utiliza apenas a interface de utilizador |
| [2: Ligar um agente de browser](lab2/README.md) | Detetar ferramentas, automatizar o Chromium e traduzir chamadas de ferramentas para um fornecedor de modelos | [Adaptador e agente de browser](lab2/code/README.md) |
| [3: Criar um servidor meteorológico](lab3/README.md) | Publicar ferramentas tipadas, recursos e solicitações; depurar stdio e HTTP | [Exemplo meteorológico](lab3/code/weather_mcp/README.md) |
| [4: Automatizar um fluxo de trabalho de desenvolvimento](lab4/README.md) | Autorizar a clonagem do GitHub e o lançamento do editor; testar sem escritas externas | [Git/exemplo de editor](lab4/code/github_mcp_server/README.md) |

O [vídeo do workshop](https://youtu.be/r34Csn3rkeQ) e as capturas de ecrã
são anteriores a esta migração. Utilize o código e os comandos incluídos no repositório em vez de
reconstruir ficheiros antigos de modelos do Toolkit.

## Versões e pré-requisitos

A base reproduzível é o CPython **3.13.17**, SDK Python MCP **2.3.0**,
SDK Python OpenAI **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, e o Inspector opcional **2.18.0** com Node.js **26.14.0 LTS**.
As versões fixadas do fornecedor de modelos e da biblioteca de browser são versões testadas e disponíveis,
não alegações de que sejam os pacotes mais recentes publicados.

Instale primeiro o Python e o Git. Para os exercícios visuais, instale o VS Code,
as extensões Python e Python Debugger e o
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
O GitHub Copilot é opcional. Não é necessário nenhum recurso nem credencial do Azure para os fluxos
predefinidos do browser e do/tempo ou para os testes automatizados.

**Microsoft Foundry** é o nome atual do produto. Os rótulos da interface do Toolkit e a
disponibilidade do fornecedor dependem da versão da extensão e da conta. O nome de uma
implementação de modelo pertence ao seu recurso; não o substitua pelo nome de um modelo de
uma captura de ecrã antiga. O agente opcional utiliza
[a API v1 do Azure OpenAI nos Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
em `/openai/v1/`, não o endpoint descontinuado do GitHub Models nem uma API de pré-visualização antiga.

## Instalar e testar o módulo completo

Execute estes comandos do PowerShell a partir deste diretório. Um caminho curto para o ambiente virtual
evita o antigo limite máximo de comprimento dos caminhos do Windows na `pywin32` dependência.
Utilize um ambiente novo em vez de reutilizar o interpretador de outro projeto.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Espere um número de testes diferente de zero e nenhuma falha. A execução predefinida do agente inicia o
Chromium, navega até uma página incluída e apresenta `resultType: "complete"` com
`structuredContent.title` igual a `MCP browser lesson`. Não chama um modelo.
No macOS/e no Linux, utilize `python3`, um caminho curto como `/tmp/mcp10-env`e esse
ambiente `bin/python`; os pré-requisitos de sistema do Playwright para Linux podem exigir
`python -m playwright install --with-deps chromium`.

Os ficheiros de bloqueio incluídos no repositório registam as versões exatas das dependências e os respetivos hashes. Como
alternativa ao pip, instale o uv **0.13.10** e execute:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Estas são lições executadas a partir do código-fonte, não distribuições Python instaladas. Se um
repositório de pacotes não estiver disponível, utilize um espelho aprovado ou resolva o problema de TLS;
não desative a verificação de certificados. Consulte
[a configuração do Inspector](inspector/README.md) para conhecer o processo opcional de compilação a partir do código-fonte.

### Alterar dependências

Mantenha `pyproject.toml`, `uv.lock`, e `requirements.lock` sincronizados. Após uma
alteração intencional de dependências, utilize a versão documentada do uv para regenerar
os dois ficheiros de bloqueio a partir deste diretório:

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

Atualize a base de versões acima quando necessário. O fluxo de trabalho de validação do Sample
verifica se o manifesto está de acordo com `uv.lock` e se os requisitos com hashes verificados correspondem a uma exportação congelada. Em seguida, testa os dois métodos de instalação documentados
em ambientes limpos separados, incluindo os testes locais do cliente HTTP
e do servidor/e o fluxo predefinido do agente de browser, que utiliza uma página local. Estas verificações não
validam o acesso opcional a modelos em direto, o início de sessão no Azure nem as escritas externas no GitHub.
(este fragmento não tem texto traduzível)

## Compreender a ligação

Nestes exemplos, a descoberta permite que um cliente conheça a identidade do servidor,
as versões e capacidades suportadas. O cliente utiliza
`Client(..., mode="2026-07-28")` seguido de
`client.session.send_discover("2026-07-28")`, valida a resposta tipada
e adota-a. Isto contorna a cache de descoberta sintética preenchida pelo
modo de versão explícita. Verifica a versão anunciada e nunca recorre
a `initialize`. O SDK 2.3.0 trata a versão por pedido, as capacidades do cliente,
os metadados de identidade, os cabeçalhos HTTP `Mcp-Method`/`Mcp-Name` , a identidade do servidor,
as sugestões de cache e `resultType`. Cada pedido HTTP é autónomo;
Os exemplos não utilizam `Mcp-Session-Id`, SSE retomável nem estado de ligação implícito.

Os testes exercitam as rotas do SDK para ferramentas, recursos e prompts. Utilizam
dados meteorológicos sintéticos, um repositório Git local temporário, uma invocação de editor capturada
e respostas simuladas do fornecedor. Não criam repositórios GitHub
, não abrem um editor, não implementam em Azure nem geram custos de modelo.

## Ligar e implementar em segurança

Prefira stdio para ferramentas de ambiente de trabalho. O HTTP só escuta em `127.0.0.1`; a lista de permissões de Host/Origin
está ativada. Um agente alojado na cloud não consegue aceder ao endereço de loopback local
Os servidores HTTP do laboratório não têm autenticação e não são serviços de produção.
Não os exponha através de túneis públicos nem altere o endereço de ligação
para `0.0.0.0` como atalho.

Em produção, implemente TLS, autorização MCP com tokens vinculados à audiência,
permissões de ferramentas por utilizador, uma lista explícita de permissões de origem, quotas, tempos limite
e workers isolados. Não encaminhe credenciais do fornecedor para servidores MCP nem
aceite texto da página do servidor/como autoridade para executar mutações. Consulte as
[melhores práticas de segurança do MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
antes da implementação.

## Resolução de problemas

- Se `python --version` não for 3.13.17, instale essa versão e recrie o
  ambiente antes de instalar o ficheiro de bloqueio.
- Se o Chromium não estiver instalado, volte a executar o `playwright install chromium` comando
  com o mesmo `$python` interpretador utilizado para executar o agente.
- Se a porta 3001 já estiver a ser utilizada, pare o outro servidor antes de iniciar o
  seguinte, ou defina `PORT` e atualize o URL do cliente.
- Se `server/discover` exceder o tempo limite, verifique a versão do Python, o ambiente e os
  erros do servidor. A execução só é bem-sucedida quando a descoberta estiver concluída.
- Um teste que utiliza uma fixture não comprova que um fornecedor real, um clone do GitHub ou um anfitrião de ambiente de trabalho funcione. Siga
  separadamente os passos opcionais com serviços reais de cada laboratório.

## Próximas etapas

Comece pelo [Laboratório 1](lab1/README.md). Depois do Laboratório 4, continue para
[Módulo 11: laboratórios práticos de servidor MCP](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->