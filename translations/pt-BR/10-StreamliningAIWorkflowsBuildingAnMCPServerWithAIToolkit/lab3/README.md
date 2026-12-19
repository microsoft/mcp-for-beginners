# Laboratório 3: Crie e depure um servidor de clima

Publique uma ferramenta, um recurso e um prompt tipados com o MCP SDK **2.3.0**,
e depois inspecione o comportamento deles por stdio e Streamable HTTP.
Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Nível:** Intermediário. **Duração:** 45–90 minutos, sem incluir a configuração, os downloads
e a provisionamento da nuvem.

## Objetivos de aprendizagem

- Declarar restrições de entrada e saídas estruturadas de ferramentas.
- Diferenciar erros de execução de ferramentas de erros de protocolo JSON-RPC.
- Expor um recurso e um prompt além de uma ferramenta.
- Depurar um servidor com o protocolo atual, sem o handshake legado.
- Conectar um host de desktop compatível sem pressupor a existência de arquivos Toolkit gerados.

## Pré-requisitos

Conclua o [Laboratório 2](../lab2/README.md). Use o CPython **3.13.17**, opcional
debugpy **1.8.22**, e o Inspector opcional **2.18.0** com Node.js **26.14.0 LTS**.
Todos os comandos de instalação/e execução estão no [README do exemplo de clima](code/weather_mcp/README.md).

## Examine o servidor

Uma **ferramenta MCP** executa uma operação, um **recurso** fornece dados identificados por
um URI, e um **prompt** é um modelo de mensagem reutilizável. Um esquema descreve
os campos e as restrições que um cliente pode inspecionar antes de chamar uma ferramenta.

Abra [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` é a classe de servidor de alto nível no SDK 2.x; ela substitui o nome da versão 1.x
`FastMCP` nome. `get_weather` função aceita uma localização limitada e não vazia
e retorna um modelo Pydantic `Weather` modelo. O SDK gera esquemas de entrada
e de saída e produz `structuredContent`.

A ferramenta retorna dados didáticos determinísticos, em vez de uma previsão aleatória.
O campo `source` indica que o resultado não é uma previsão meteorológica em tempo real. Locais vazios ou compostos apenas por espaços em branco
geram erros; um erro não é retornado como uma string de sucesso.

O `weather://guide` recurso documenta essa limitação. O `weather_report`
prompt solicita que o modelo a divulgue. Liste e chame os três tipos de capacidade
com o Inspector; não confunda um modelo de prompt com uma instrução para executar
uma ferramenta automaticamente.

## Execute e conecte-se

Siga as [instruções de configuração do exemplo](code/weather_mcp/README.md#install-and-run).
O ponto de entrada aceita `stdio`, `http`, e o `streamable-http` alias.
O HTTP escuta em `http://127.0.0.1:3001/mcp`, com verificações explícitas de Host/e Origin,
respostas JSON e solicitações sem estado.

Em um Toolkit Agent Builder que usa o protocolo atual, adicione este endpoint como um servidor MCP Streamable HTTP personalizado e selecione uma implantação de modelo disponível. Pergunte:
Em um Toolkit Agent Builder que usa o protocolo atual, adicione este endpoint como um servidor MCP Streamable HTTP personalizado e selecione uma implantação de modelo disponível. Pergunte:
`What does the Seattle weather fixture say, and is it a live forecast?`
Verifique se a resposta informa que os dados são sintéticos.

Se você não tiver uma implantação aprovada, ignore o Agent Builder e use
o Inspector ou os testes automatizados abaixo. O exemplo não fornece um
perfil automático para iniciar o Agent Builder.

## Depure e verifique

Use o [guia de configuração do código-fonte e os comandos da CLI do Inspector](../inspector/README.md).
Descubra o servidor, liste as ferramentas,/os recursos/e os prompts, chame `get_weather`, leia
`weather://guide`e obtenha `weather_report` com um argumento de localização.
Inspecione o conteúdo estruturado da ferramenta e as dicas de cache disponíveis. A CLI do Inspector
pode omitir o envelope de transmissão do `resultType: "complete"`.
Para Seattle, espere `temperature_c` 21, `condition` `Sunny`, e um `source`
que identifique o resultado como um dado de exemplo para fins didáticos. Os mesmos valores não são uma
previsão para nenhuma cidade.

As [instruções de depuração do exemplo](code/weather_mcp/README.md#debug-and-test)
iniciam o debugpy apenas na interface de loopback. Defina um ponto de interrupção em `get_weather`, conecte-se ao
VS Code e chame-a pelo cliente. O fato de um processo do depurador ser iniciado não
comprova que um host visual se conectou.

No ambiente de validação na raiz do módulo, execute:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Estas são rotas reais do SDK, não chamadas feitas apenas à função Python. Os testes abrangem
metadados atuais e cabeçalhos de roteamento, recursos/prompts, entradas inválidas,
erro de recurso ausente `-32602`e solicitações HTTP independentes, sem
inicialização ou ID de sessão.

## Verifique e solucione problemas

Por que expor tanto uma ferramenta quanto um recurso? A ferramenta retorna uma observação estruturada
para uma localização; o recurso explica como interpretá-la. O
prompt é um modelo e não chama a ferramenta por si só. Uma localização em branco é
um erro, não uma previsão.

Se a porta HTTP estiver ocupada ou o Inspector não conseguir se conectar, encerre o outro processo que está escutando
e verifique a URL e o transporte em
[solução de problemas do exemplo](code/weather_mcp/README.md#troubleshooting).

Você explorou os três tipos de capacidade e suas limitações. Volte para
[a lição anterior: Laboratório 2](../lab2/README.md), ou continue para
[Laboratório 4: Automatize um fluxo de trabalho de desenvolvimento](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->