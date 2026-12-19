# Exemplo de agente de navegador

Use CPython **3.13.17**, SDK do MCP **2.3.0**, Playwright **1.65.2**,
SDK da OpenAI **3.59.0**, e o debugpy opcional **1.8.22**.
Esta lição tem como alvo [especificação do MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
O servidor encapsula diretamente o Playwright em vez de iniciar um
servidor MCP externo sem versão fixada.

Este é o complemento executável do [Laboratório 2](../README.md). Ele inicia um servidor MCP
para uma página incluída no pacote e um cliente que chama sua única ferramenta somente de leitura.
Instale o Python 3.13.17 antes de executar os comandos abaixo.

## Instalar e executar

Neste diretório, no PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

A configuração padrão, sem credenciais, usa stdio. Ela descobre explicitamente o servidor,
imprime o protocolo `2026-07-28`, e retorna um resumo da página com o título
`MCP browser lesson` e três cabeçalhos. O Chromium navega
`https://lesson.invalid/`, mas o Playwright atende a essa solicitação usando
`lesson.html`; todas as outras solicitações de rede são abortadas.

Para uv, defina `UV_PROJECT_ENVIRONMENT` como o caminho curto dedicado
`$env:TEMP\mcp10-browser-uv` antes de sincronizar. Execute estes comandos:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Consulte as
[notas de configuração e plataforma do módulo](../../README.md#install-and-test-the-complete-module).

## Usar Streamable HTTP

Em um terminal, volte ao diretório desta amostra e defina `$python` como o
interpretador do ambiente que você criou. Para pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Para uv, defina o ambiente do projeto como o mesmo caminho usado para `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Inicie o servidor:

```powershell
& $python .\browser_server.py http
```

Em um segundo terminal, volte ao diretório desta amostra e defina `$python` como
o interpretador do ambiente que você criou. Para pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Para uv, defina o ambiente do projeto como o mesmo caminho usado para `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Em seguida, inicie o cliente usando qualquer um dos ambientes:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` altera em conjunto o listener e a lista de permissões de Host/e Origin. Atualize também a
URL do cliente. O servidor é associado apenas à interface de loopback; não exponha publicamente este servidor de ensino sem autenticação. Interrompa-o com Ctrl+C ao terminar.
O servidor é associado apenas à interface de loopback; não exponha publicamente este servidor de ensino sem autenticação. Interrompa-o com Ctrl+C ao terminar.

## Inferência opcional com o Microsoft Foundry

Use uma implantação existente compatível com ferramentas. O endpoint deve ser a URL base HTTPS do
recurso, não uma URL de projeto nem uma URL que já termine em `/openai/v1/`.
Defina as credenciais no terminal ou em um gerenciador de segredos aprovado, nunca no
controle de versão. Por exemplo:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Isso habilita a inferência paga. O cliente chama a
[API de conclusões de chat v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
com o nome da sua implantação, chamadas assíncronas, sem novas tentativas automáticas de inferência,
e um loop de ferramentas limitado. Ele não usa MCP Sampling nem um endpoint descontinuado do GitHub Models.
Relate os erros do provedor em vez de substituir credenciais ausentes
ou implantações indisponíveis por um modelo codificado diretamente.

## Inspecionar, depurar e testar

Use as [instruções compartilhadas do Inspector](../../inspector/README.md) com
`browser_server.py stdio` ou o endpoint HTTP. Chame `inspect_lesson_page`
com `{}`A ausência do Chromium gera um erro da ferramenta: execute o comando de instalação do navegador
em vez de presumir que um navegador do sistema seja compatível.

Para usar pontos de interrupção em Python, selecione este ambiente virtual no VS Code e
inicie o script pelo Python Debugger ou execute:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Conecte o depurador à porta 5678 e conecte o cliente separadamente.
Não há um perfil de depuração do Toolkit pré-configurado incluído.

Para todos os testes, crie o [ambiente de validação na raiz do módulo](../../README.md#install-and-test-the-complete-module),
e execute a partir do diretório do módulo:

```powershell
& $python -m pytest -q tests
```

Isso abrange a execução real do navegador, descoberta por stdio moderno/e HTTP, metadados do protocolo
mensagens tipadas de ferramentas do provedor e chamadas inválidas ao provedor. A inferência
ao vivo do Foundry e os hosts visuais exigem validação interativa separada.

## Solução de problemas

- Se a ferramenta do navegador informar que o Chromium está ausente, execute
  `& $python -m playwright install chromium` no mesmo ambiente.
- Se a conexão HTTP falhar, inicie o servidor primeiro, verifique a URL e a porta
  e pare qualquer outro servidor que esteja usando essa porta.
- Se `server/discover` atingir o tempo limite, verifique a versão do Python selecionada e o ambiente
  e procure erros do servidor. Um tempo limite significa que a descoberta não foi
  concluída; não considere isso uma execução bem-sucedida nem use silenciosamente um protocolo mais antigo. Se o stdio continuar indisponível, tente as etapas locais de
  protocolo. Se o stdio continuar indisponível, tente as etapas locais de
  [Streamable HTTP](#use-streamable-http) em vez disso.
- Se `--model` informar que faltam variáveis de ambiente, defina os três
  `AZURE_OPENAI_...` valores descritos acima. Verifique o acesso à implantação e os detalhes de erro do
  provedor, em vez de inserir credenciais em arquivos de código-fonte.

Voltar ao [Laboratório 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->