# Servidor MCP meteorológico

Aprenda a utilizar ferramentas, recursos e prompts tipados.
Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilize o CPython **3.13.17**, SDK MCP **2.3.0**, debugpy opcional **1.8.22**,
e o Inspector opcional **2.18.0**. Os dados meteorológicos são dados de teste determinísticos,
não uma previsão em tempo real; não é necessária uma conta externa de meteorologia.

Este é o complemento executável do [Laboratório 3](../../README.md). Uma ferramenta executa
a consulta meteorológica, um recurso explica os dados de teste e um prompt fornece um
pedido reutilizável para um modelo.

## Instalar e executar

A partir deste diretório no PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Mantenha o servidor em execução. O respetivo ponto final é `http://127.0.0.1:3001/mcp`.
Em alternativa, para utilizar stdio, execute `& $python .\src\__init__.py stdio` através de um cliente
MCP; o stdout está reservado para mensagens do protocolo. Pare o servidor HTTP com
Ctrl+C quando terminar.

Para o uv, defina `UV_PROJECT_ENVIRONMENT` como um caminho dedicado e curto, como
`$env:TEMP\mcp10-weather-uv`. Para utilizar a resolução transitiva incluída no repositório, execute
`uv sync --frozen --extra dev
--python 3.13.17`, depois `uv run --frozen python src/__init__.py http`.
Consulte as [notas de configuração e de plataforma do módulo](../../../README.md#install-and-test-the-complete-module).

## Exercitar todas as funcionalidades

Siga a [configuração partilhada do Inspector](../../../inspector/README.md) em vez de
instalar o antigo conjunto de dependências do Inspector 2.0. É opcional e não faz
parte das dependências de execução do servidor.

| Operação | Entrada | Resultado esperado |
| --- | --- | --- |
| `server/discover` | Sem argumentos | Inclui `2026-07-28` e a identidade do servidor |
| `tools/list` | Sem argumentos | `get_weather` com esquemas de entrada e saída |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`e uma origem de dados sintéticos |
| `resources/read` | `weather://guide` | Explica os dados do conjunto de teste |
| `prompts/get` | `weather_report`, Seattle | Nota sobre dados sintéticos |

Apresente a lista de recursos e prompts antes de os consultar. Localizações vazias geram um
resultado da ferramenta com `isError: true`; recursos inexistentes geram um erro JSON-RPC
`-32602`. O SDK fornece os `resultType`obrigatórios, metadados de identidade e
indicações de cache sem serialização personalizada do protocolo.

No Agent Builder, adicione manualmente o ponto final HTTP Streamable local e
selecione uma implementação disponível à sua escolha. Não é fornecida qualquer `.aitk` configuração nem ligação
automática. Um agente alojado na nuvem não consegue aceder ao servidor no endereço de loopback.

## Depurar e testar

Pare o serviço de escuta existente, selecione este ambiente no VS Code e inicie:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Ligue o Python Debugger a `127.0.0.1:5678`, defina um ponto de interrupção em `get_weather`,
e ligue o Inspector separadamente. Não existe nenhum perfil de lançamento composto pré-configurado. Para validação automatizada, instale o
ambiente de testes do
[diretório raiz do módulo](../../../README.md#install-and-test-the-complete-module),
e execute a partir do diretório do módulo:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Os testes abrangem a ferramenta meteorológica, o recurso e o prompt através do SDK real.
A depuração visual e as ligações ao Agent Builder requerem uma verificação interativa.

## Configurar o HTTP em segurança

Defina `PORT` antes do arranque para selecionar outra porta e atualize o URL do cliente.
O servidor só aceita o Host de loopback correspondente/e a origem correspondente. Não tem
autenticação: não o disponibilize através de um túnel nem o associe a um endereço público.
Para autorização, TLS, isolamento e permissões por utilizador em produção, consulte
os [limites da implementação](../../../README.md#connect-and-deploy-safely).

## Resolução de problemas

- Se o serviço de escuta não conseguir iniciar porque a porta 3001 está ocupada, pare o outro
  servidor ou defina `PORT` e atualize o URL do cliente.
- Se o Inspector não conseguir estabelecer ligação, verifique se o servidor está em execução e se
  selecionou HTTP para o URL de loopback ou stdio para o comando Python.
- Se uma ferramenta indicar uma localização inválida, forneça uma cadeia não vazia com, no máximo,
  120 caracteres. Um recurso em falta é um erro de protocolo, não dados meteorológicos.

Regressar ao [Laboratório 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->