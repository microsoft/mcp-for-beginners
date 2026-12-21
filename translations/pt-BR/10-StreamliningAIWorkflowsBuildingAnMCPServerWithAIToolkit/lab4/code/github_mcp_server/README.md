# Servidor MCP de fluxo de trabalho do GitHub

Aprenda sobre autorização explícita para clonar repositórios Git e iniciar editores.
Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use o CPython **3.13.17**, SDK do MCP **2.3.0**, debugpy opcional **1.8.22**,
e o Inspector opcional **2.18.0**. Essas ferramentas locais de ensino não são um
serviço de produção autenticado.

Este é o material complementar executável do [Laboratório 4](../../README.md). O servidor expõe
duas ferramentas, mas o operador precisa autorizar explicitamente os efeitos colaterais delas.
Uma lista de permissões é o conjunto de URLs de repositórios que o operador permite.

## Instalar e executar

Neste diretório, no PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

O endpoint é `http://127.0.0.1:3001/mcp`. Para clientes stdio, use o mesmo
interpretador com `src\__init__.py stdio`. As duas ferramentas são listadas imediatamente,
mas os efeitos colaterais são recusados até que o operador configure as permissões.
Quando terminar, pare o servidor HTTP com Ctrl+C.

Para o uv, defina `UV_PROJECT_ENVIRONMENT` como um caminho exclusivo e curto, por exemplo
`$env:TEMP\mcp10-github-uv`.
`uv sync --frozen --extra dev
--python 3.13.17`, depois `uv run --frozen python src/__init__.py http`.
Consulte as [observações de configuração e de plataforma do módulo](../../../README.md#install-and-test-the-complete-module).

## Autorizar um fluxo de trabalho específico

Pare o listener antes de alterar o ambiente dele. No seu próprio terminal,
selecione um espaço de trabalho existente e exclusivo que não seja o checkout do currículo.
Use um repositório do GitHub por HTTPS que você tenha autorização para ler:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Crie `C:\mcp-workshop` por conta própria primeiro; o servidor não escolherá um espaço de trabalho
para você. No macOS e no/Linux, use um caminho absoluto nativo para o executável do VS Code, não
um wrapper de shell. O Insiders usa `MCP_VSCODE_INSIDERS_EXE` e o
`use_insiders: true` argumento da ferramenta.

| Ferramenta | Argumentos | Resultado estruturado em caso de sucesso |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Pasta e URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Pasta e editor |

Use uma URL exata da lista de permissões e uma nova pasta de destino relativa para a clonagem.
A inicialização do editor aceita uma pasta relativa existente e um `use_insiders`.
Várias URLs de repositórios aprovadas podem ser separadas por vírgulas. Não são aceitos curingas,
credenciais em URLs, URLs locais do Git nem hosts arbitrários.
Os submódulos não são clonados recursivamente. Os argumentos de pasta devem ser resolvidos estritamente
dentro do espaço de trabalho. Não conceda acesso de gravação a esse espaço de trabalho a usuários locais não confiáveis:
as verificações de caminho não são um sandbox contra alterações simultâneas no sistema de arquivos.

Primeiro, teste a descoberta e o comportamento de recusa com as
[instruções compartilhadas do Inspector](../../../inspector/README.md). Uma clonagem real
requer aprovação do operador e acesso à rede. Um resultado da ferramenta que confirme a inicialização do editor
não comprova que a interface gráfica foi exibida nem que o projeto é confiável.
Revise o código clonado e use o Workspace Trust do VS Code antes de habilitar extensões,
tarefas ou scripts do projeto.

## Depurar e testar

Pare o listener e inicie-o com o debugpy:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

No VS Code, selecione o ambiente e conecte o Python Debugger à porta 5678.
Conecte o cliente MCP separadamente; não há um perfil de inicialização automático do Toolkit.

Para exercitar as ferramentas sem ações externas do GitHub ou da área de trabalho, use o
[ambiente de validação na raiz do módulo](../../../README.md#install-and-test-the-complete-module).
No diretório do módulo:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Os testes usam um repositório Git temporário, um processo do editor capturado e o despacho real de
ferramentas MCP. Eles não clonam do GitHub, não modificam o checkout do currículo
nem iniciam um editor de verdade.

## Limites da implantação

O HTTP é vinculado ao loopback com uma lista de permissões exata de Host/e Origin. Defina `PORT` para alterá-la
e atualize todas as URLs dos clientes. Não publique o listener sem autenticação.
Prefira stdio para aplicativos de desktop. O uso em produção requer os
[controles de autorização e isolamento](../../../README.md#connect-and-deploy-safely)
descritos na visão geral do módulo.

## Solução de problemas

- Se a clonagem for recusada, verifique se a URL corresponde exatamente a uma entrada em
  `MCP_ALLOWED_REPOSITORIES`, e se `MCP_WORKSPACE` existe. Reinicie o
  servidor depois de alterar as variáveis de ambiente.
- Se o destino já existir, escolha outra pasta relativa. Após um
  tempo limite, inspecione qualquer destino parcial antes de tentar novamente.
- Se a inicialização do editor for recusada, confirme sua aprovação, `MCP_ALLOW_EDITOR`,
  o caminho nativo do executável e a pasta existente. Uma tentativa de inicialização
  não comprova que uma janela do editor foi aberta.
- Se a porta 3001 estiver ocupada, pare o outro listener ou defina `PORT` e atualize a
  URL do cliente.

Voltar ao [Laboratório 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->