# Exemplo de agente de browser

Utilize CPython **3.13.17**, SDK do MCP **2.3.0**, Playwright **1.65.2**,
SDK da OpenAI **3.59.0**, e debugpy opcional **1.8.22**.
Esta lição tem como alvo [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
O servidor integra diretamente o Playwright, em vez de iniciar um servidor externo sem versão fixada
MCP.

Esta é a implementação executável que acompanha [Laboratório 2](../README.md). Inicia um servidor MCP
para uma página incluída no pacote e um cliente que chama a sua única ferramenta só de leitura.
Instale Python 3.13.17 antes de executar os comandos abaixo.

## Instalar e executar

Neste diretório, no PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

A configuração predefinida, sem credenciais, usa stdio. Descobre explicitamente o servidor,
imprime o protocolo `2026-07-28`, e devolve um resumo da página com o título
`MCP browser lesson` e três cabeçalhos. O Chromium navega
`https://lesson.invalid/`, mas o Playwright satisfaz esse pedido a partir de
`lesson.html`; todos os restantes pedidos de rede são anulados.

Para uv, defina `UV_PROJECT_ENVIRONMENT` para o caminho curto dedicado
`$env:TEMP\mcp10-browser-uv` antes de sincronizar. Execute estes comandos:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Consulte as
[notas de configuração e de plataforma do módulo](../../README.md#install-and-test-the-complete-module).

## Utilizar Streamable HTTP

Num terminal, volte a este diretório de exemplo e defina `$python` para o
interpretador do ambiente que criou. Para pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Para uv, defina o ambiente do projeto para o mesmo caminho que usou para `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Inicie o servidor:

```powershell
& $python .\browser_server.py http
```

Num segundo terminal, volte a este diretório de exemplo e defina `$python` para
o interpretador do ambiente que criou. Para pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Para uv, defina o ambiente do projeto para o mesmo caminho que usou para `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Em seguida, inicie o cliente com qualquer um dos ambientes:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` altera o listener e a lista de permissões de Host/e Origin em conjunto. Atualize o URL do
cliente também. O servidor associa-se apenas à interface de loopback; não exponha publicamente este
servidor didático sem autenticação. Pare-o com Ctrl+C quando terminar.

## Inferência opcional com Microsoft Foundry

Utilize uma implementação existente compatível com ferramentas. O endpoint tem de ser o URL base HTTPS do
recurso, não um URL de projeto nem um URL que já termine em `/openai/v1/`.
Defina as credenciais no terminal ou num gestor de segredos aprovado, nunca no código-fonte
de controlo. Por exemplo:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Isto ativa a inferência paga. O cliente chama a API
[de conclusões de chat v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
com o nome da implementação, chamadas assíncronas, sem novas tentativas automáticas de inferência,
e um ciclo limitado de ferramentas. Não utiliza MCP Sampling nem um endpoint descontinuado do GitHub Models
. Comunique os erros do fornecedor em vez de substituir credenciais em falta
ou implementações indisponíveis por um modelo codificado diretamente.

## Inspecionar, depurar e testar

Utilize as [instruções partilhadas do Inspector](../../inspector/README.md) com
`browser_server.py stdio` ou o endpoint HTTP. Chame `inspect_lesson_page`
com `{}`. Se o Chromium estiver em falta, a ferramenta devolve um erro: execute o comando de instalação do browser
em vez de presumir que um browser do sistema é compatível.

Para pontos de interrupção Python, selecione este ambiente virtual no VS Code e
inicie o script através do Python Debugger ou execute:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Associe o depurador à porta 5678 e ligue o cliente separadamente.
Não está incluído nenhum perfil de depuração pré-configurado do Toolkit.

Para todos os testes, crie o ambiente de validação na raiz do [módulo](../../README.md#install-and-test-the-complete-module),
e execute a partir do diretório do módulo:

```powershell
& $python -m pytest -q tests
```

Isto abrange a execução real do browser, a descoberta moderna por stdio e/HTTP e metadados de protocolo
, mensagens de ferramentas tipadas do fornecedor e chamadas inválidas ao fornecedor. A inferência Foundry em direto e os anfitriões visuais requerem validação interativa separada.
A inferência Foundry em direto e os anfitriões visuais requerem validação interativa separada.

## Resolução de problemas

- Se a ferramenta do browser indicar que falta o Chromium, execute
  `& $python -m playwright install chromium` no mesmo ambiente.
- Se a ligação HTTP falhar, inicie primeiro o servidor, verifique o URL e a porta,
  e pare qualquer outro servidor que esteja a utilizar essa porta.
- Se `server/discover` exceder o tempo limite, verifique a versão de Python selecionada e o
  ambiente e procure erros do servidor. Um tempo limite significa que a descoberta não foi
  concluída; não o considere uma execução bem-sucedida nem utilize silenciosamente um protocolo
  mais antigo. Se o stdio continuar indisponível, experimente os passos locais de
  [Streamable HTTP](#use-streamable-http) em vez disso.
- Se `--model` indicar que faltam variáveis de ambiente, defina os três
  `AZURE_OPENAI_...` valores descritos acima. Verifique o acesso à implementação e os
  detalhes de erro do fornecedor, em vez de colocar credenciais em ficheiros de código-fonte.

Voltar ao [Laboratório 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->