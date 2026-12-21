# Servidor MCP de clima

Aprenda sobre ferramentas tipadas, recursos e prompts.
Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use CPython **3.13.17**, SDK do MCP **2.3.0**, debugpy opcional **1.8.22**,
e Inspector opcional **2.18.0**. Os dados meteorológicos são um conjunto de dados determinístico de exemplo,
não uma previsão em tempo real; não é necessária uma conta externa de serviços meteorológicos.

Este é o material complementar executável do [Lab 3](../../README.md). Uma ferramenta executa
a consulta meteorológica, um recurso explica os dados de exemplo e um prompt fornece uma
solicitação reutilizável para um modelo.

## Instalação e execução

Neste diretório, no PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Mantenha o servidor em execução. O endpoint é `http://127.0.0.1:3001/mcp`.
Para usar stdio, em vez disso, execute `& $python .\src\__init__.py stdio` por meio de um cliente MCP
; o stdout é reservado para mensagens do protocolo. Pare o servidor HTTP com
Ctrl+C ao terminar.

Para usar uv, defina `UV_PROJECT_ENVIRONMENT` como um caminho curto e dedicado, por exemplo
`$env:TEMP\mcp10-weather-uv`. Para usar a resolução transitiva incluída no repositório, execute
`uv sync --frozen --extra dev
--python 3.13.17`, depois `uv run --frozen python src/__init__.py http`.
Consulte as [notas de configuração e de plataforma do módulo](../../../README.md#install-and-test-the-complete-module).

## Exercite todos os recursos

Siga a [configuração compartilhada do Inspector](../../../inspector/README.md) em vez de
instalar o antigo pacote de dependências do Inspector 2.0. Ele é opcional e não faz
parte das dependências de execução do servidor.

| Operação | Entrada | Resultado esperado |
| --- | --- | --- |
| `server/discover` | Sem argumentos | Inclui `2026-07-28` e a identidade do servidor |
| `tools/list` | Sem argumentos | `get_weather` com esquemas de entrada e saída |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`e uma fonte de dados sintéticos |
| `resources/read` | `weather://guide` | Explica os dados de exemplo |
| `prompts/get` | `weather_report`, Seattle | Ressalva sobre dados sintéticos |

Liste os recursos e prompts antes de lê-los. Locais vazios produzem um
resultado da ferramenta com `isError: true`; recursos ausentes geram um erro JSON-RPC
`-32602`. O SDK fornece os `resultType`obrigatórios, metadados de identidade e
dicas de cache sem serialização personalizada do protocolo.

Para o Agent Builder, adicione manualmente o endpoint HTTP Streamable local e
selecione uma implantação disponível de sua preferência. Nenhuma `.aitk` configuração é fornecida, nem há
conexão automática. Um agente hospedado na nuvem não consegue acessar o servidor em loopback.

## Depuração e testes

Pare o listener existente, selecione este ambiente no VS Code e inicie:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Anexar o depurador do Python a `127.0.0.1:5678`, defina um ponto de interrupção em `get_weather`,
e conecte o Inspector separadamente. Não há um perfil de inicialização composta
pré-configurado. Para validação automatizada, instale o ambiente de testes da
[raiz do módulo](../../../README.md#install-and-test-the-complete-module),
e execute no diretório do módulo:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Os testes abrangem a ferramenta meteorológica, o recurso e o prompt usando o SDK real.
A depuração visual e as conexões do Agent Builder exigem uma verificação interativa.

## Configuração segura de HTTP

Defina `PORT` antes da inicialização para selecionar outra porta e atualize a URL do cliente.
O servidor aceita somente o Host de loopback correspondente/e a Origin. Ele não tem
autenticação: não o publique por meio de um túnel nem o vincule a um endereço público.
Para autorização, TLS, isolamento e permissões por usuário em produção, consulte
o [limite de implantação](../../../README.md#connect-and-deploy-safely).

## Solução de problemas

- Se o listener não iniciar porque a porta 3001 está ocupada, pare o outro
  servidor ou defina `PORT` e atualize a URL do cliente.
- Se o Inspector não conseguir se conectar, verifique se o servidor está em execução e se você
  selecionou HTTP para a URL de loopback ou stdio para o comando Python.
- Se uma ferramenta informar um local inválido, forneça uma string não vazia de, no máximo,
  120 caracteres. Um recurso ausente é um erro de protocolo, não dados meteorológicos.

Voltar ao [Lab 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->