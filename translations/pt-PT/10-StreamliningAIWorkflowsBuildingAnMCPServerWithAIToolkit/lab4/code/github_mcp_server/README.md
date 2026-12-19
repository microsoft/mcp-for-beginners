# Servidor MCP de workflow do GitHub

Aprenda a autorizar explicitamente a clonagem de repositórios Git e o lançamento de editores.
Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilize CPython **3.13.17**, o SDK MCP **2.3.0**, o debugpy opcional **1.8.22**,
e o Inspector opcional **2.18.0**. Estas ferramentas locais de ensino não são um
serviço de produção autenticado.

Este é o complemento executável do [Laboratório 4](../../README.md). O servidor disponibiliza
duas ferramentas, mas o operador tem de autorizar explicitamente os respetivos efeitos secundários.
Uma lista de permissões é o conjunto de URLs de repositórios que o operador permite.

## Instalar e executar

A partir deste diretório, no PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

O endpoint é `http://127.0.0.1:3001/mcp`. Para clientes stdio, utilize o mesmo
interpretador com `src\__init__.py stdio`. Ambas as ferramentas são apresentadas de imediato,
mas os efeitos secundários são recusados até o operador configurar as permissões.
Quando terminar, pare o servidor HTTP com Ctrl+C.

Para o uv, defina `UV_PROJECT_ENVIRONMENT` como um caminho curto e dedicado, por exemplo
`$env:TEMP\mcp10-github-uv`. Para aplicar a resolução transitiva incluída no repositório, execute
`uv sync --frozen --extra dev
--python 3.13.17`, e depois `uv run --frozen python src/__init__.py http`.
Consulte as [notas de configuração e de plataforma do módulo](../../../README.md#install-and-test-the-complete-module).

## Autorizar um workflow específico

Pare o serviço de escuta antes de alterar o ambiente. No seu próprio terminal,
selecione uma área de trabalho dedicada já existente, que não seja a cópia do currículo.
Utilize um repositório GitHub HTTPS ao qual esteja autorizado a aceder:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Crie `C:\mcp-workshop` primeiro, por sua conta; o servidor não escolherá uma área de trabalho
por si. No macOS e no/Linux, utilize o caminho absoluto nativo do executável do VS Code, e não
um wrapper de shell. A versão Insiders utiliza `MCP_VSCODE_INSIDERS_EXE` e o
`use_insiders: true` argumento da ferramenta.

| Ferramenta | Argumentos | Resultado estruturado bem-sucedido |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Pasta e URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Pasta e editor |

Para clonar, utilize um URL exato da lista de permissões e uma nova pasta de destino relativa.
O lançamento do editor utiliza uma pasta relativa existente e, opcionalmente, `use_insiders`.
É possível separar por vírgulas vários URLs de repositórios aprovados. Não são aceites carateres universais,
credenciais nos URLs, URLs Git locais nem anfitriões arbitrários.
Os submódulos não são clonados recursivamente. Os argumentos de pasta têm de ser resolvidos estritamente
dentro da área de trabalho. Não conceda acesso de escrita a utilizadores locais não fidedignos a essa
área de trabalho: as verificações de caminhos não constituem uma sandbox contra alterações simultâneas ao sistema de ficheiros.

Comece por testar a descoberta e o comportamento de recusa com as
[instruções partilhadas do Inspector](../../../inspector/README.md). Uma clonagem real
requer aprovação do operador e acesso à rede. Um resultado da ferramenta que confirme o
lançamento do editor não prova que a interface gráfica tenha sido apresentada nem que o projeto seja fidedigno.
Analise o código clonado e utilize a funcionalidade Workspace Trust do VS Code antes de ativar extensões,
tarefas ou scripts do projeto.

## Depurar e testar

Pare o serviço de escuta e inicie-o sob o debugpy:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

No VS Code, selecione o ambiente e estabeleça ligação na porta 5678 com o Python Debugger.
Ligue o cliente MCP separadamente; não existe qualquer perfil de lançamento automático do Toolkit.

Para testar as ferramentas sem ações externas do GitHub ou do ambiente de trabalho, utilize o
[ambiente de validação na raiz do módulo](../../../README.md#install-and-test-the-complete-module).
A partir do diretório do módulo:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Os testes utilizam um repositório Git temporário, um processo do editor capturado e o
encaminhamento real de chamadas às ferramentas MCP. Não clonam nada do GitHub, não modificam a cópia do currículo
nem iniciam um editor real.

## Limites de implementação

O HTTP está associado à interface de loopback, com uma lista de permissões exata para Host/e Origin. Defina `PORT` para o alterar
e atualize todos os URLs dos clientes. Não publique o serviço de escuta sem autenticação.
Prefira stdio para aplicações de ambiente de trabalho. A utilização em produção requer os
[controlos de autorização e isolamento](../../../README.md#connect-and-deploy-safely)
descritos na visão geral do módulo.

## Resolução de problemas

- Se a clonagem for recusada, verifique se o URL corresponde exatamente a uma entrada em
  `MCP_ALLOWED_REPOSITORIES`, e se `MCP_WORKSPACE` existe. Reinicie o
  servidor depois de alterar as variáveis de ambiente.
- Se o destino já existir, escolha outra pasta relativa. Após um
  tempo limite, inspecione qualquer destino parcial antes de tentar novamente.
- Se o lançamento do editor for recusado, confirme a sua aprovação, `MCP_ALLOW_EDITOR`,
  o caminho do executável nativo e a pasta existente. Uma tentativa de lançamento
  não prova que tenha sido aberta uma janela do editor.
- Se a porta 3001 estiver ocupada, pare o outro serviço de escuta ou defina `PORT` e atualize o
  URL do cliente.

Regresse ao [Laboratório 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->