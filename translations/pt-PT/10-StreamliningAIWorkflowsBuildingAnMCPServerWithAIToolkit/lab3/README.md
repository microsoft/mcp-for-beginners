# Laboratório 3: Criar e depurar um servidor meteorológico

Publique uma ferramenta meteorológica tipada, um recurso e um prompt com o SDK MCP **2.3.0**,
e, em seguida, inspecione o seu comportamento através de stdio e HTTP Streamable.
Esta lição tem como alvo [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Nível:** Intermédio. **Duração:** 45–90 minutos, excluindo a configuração, as transferências,
e o aprovisionamento na cloud.

## Objetivos de aprendizagem

- Definir restrições de entrada e saídas estruturadas das ferramentas.
- Distinguir erros de execução de ferramentas de erros do protocolo JSON-RPC.
- Expor um recurso e um prompt, além de uma ferramenta.
- Depurar um servidor com o protocolo atual sem o handshake legado.
- Ligar um anfitrião desktop compatível sem pressupor a existência de ficheiros Toolkit gerados.

## Pré-requisitos

Conclua [Laboratório 2](../lab2/README.md). Utilize CPython **3.13.17**, opcional
debugpy **1.8.22**, e, opcionalmente, o Inspector **2.18.0** com Node.js **26.14.0 LTS**.
Todos os comandos de instalação//execução estão no [README do exemplo meteorológico](code/weather_mcp/README.md).

## Examine o servidor

Uma **ferramenta MCP** executa uma operação, um **recurso** fornece dados identificados por
um URI, e um **prompt** é um modelo reutilizável de mensagem. Um esquema descreve
os campos e as restrições que um cliente pode inspecionar antes de chamar uma ferramenta.

Abra [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` é a classe de servidor de alto nível no SDK 2.x; substitui o nome
`FastMCP` da versão 1.x. A `get_weather` função aceita um valor limitado e não vazio
localização e devolve um modelo Pydantic `Weather` . O SDK gera os esquemas de entrada e
de saída e produz `structuredContent`.

A ferramenta devolve dados didáticos determinísticos, em vez de uma previsão aleatória.
O respetivo `source` campo indica que o resultado não corresponde a condições meteorológicas em tempo real. Localizações vazias ou compostas apenas por espaços em branco
geram erros; um erro não é devolvido como uma cadeia de caracteres de sucesso.

O `weather://guide` recurso documenta esta limitação. O prompt pede ao modelo que a divulgue. Liste e invoque os três tipos de capacidade `weather_report`
com o Inspector; não confunda um modelo de prompt com uma instrução para executar
automaticamente uma ferramenta.
automaticamente uma ferramenta.

## Executar e ligar

Siga [a configuração do exemplo](code/weather_mcp/README.md#install-and-run).
O ponto de entrada suporta `stdio`, `http`, e o `streamable-http` alias.
O HTTP escuta em `http://127.0.0.1:3001/mcp`, com verificações explícitas de Host/e Origin,
respostas JSON e pedidos sem estado.

Num Agent Builder do Toolkit com o protocolo atual, adicione este endpoint como um servidor MCP HTTP Streamable personalizado e selecione uma implementação de modelo disponível. Pergunte:
Verifique se a resposta divulga que os dados são sintéticos.
`What does the Seattle weather fixture say, and is it a live forecast?`
Se não tiver uma implementação aprovada, ignore o Agent Builder e use

O exemplo não fornece um perfil de lançamento automático do Agent Builder.
O exemplo não fornece um perfil de lançamento automático do Agent Builder.
O exemplo não fornece um perfil de lançamento automático do Agent Builder.

## Depurar e verificar

Utilize [a configuração de origem e os comandos CLI do Inspector](../inspector/README.md).
Descubra o servidor, liste as ferramentas/os recursos/os prompts, invoque `get_weather`, leia
`weather://guide`e obtenha `weather_report` com um argumento de localização.
Inspecione o conteúdo estruturado da ferramenta e as indicações de cache disponíveis. A CLI do Inspector
poderá omitir o envelope da mensagem `resultType: "complete"`.
Para Seattle, espere `temperature_c` 21, `condition` `Sunny`e um `source`
que identifica o resultado como um conjunto de dados didático. Os mesmos valores não são uma
previsão para qualquer cidade.

As [instruções de depuração do exemplo](code/weather_mcp/README.md#debug-and-test)
iniciam o debugpy apenas no loopback. Defina um ponto de interrupção em `get_weather`, ligue o
VS Code e invoque-o a partir do cliente. O início de um processo de depuração não é
prova de que um anfitrião visual se ligou.

No ambiente de validação da raiz do módulo, execute:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Estas são rotas reais do SDK, não chamadas apenas à função Python. Os testes abrangem
metadados e cabeçalhos de encaminhamento atuais, recursos/prompts, entradas inválidas,
erro de recurso inexistente `-32602`e pedidos HTTP independentes sem
inicialização nem ID de sessão.

## Verificar e resolver problemas

Porquê expor uma ferramenta e um recurso? A ferramenta devolve uma observação estruturada
para uma localização; o recurso explica como interpretá-la. O
prompt é um modelo e não invoca a ferramenta por si só. Uma localização em branco é
um erro, não uma previsão.

Se a porta HTTP estiver ocupada ou o Inspector não conseguir ligar-se, pare o outro listener
e verifique o URL e o transporte nas
[instruções de resolução de problemas do exemplo](code/weather_mcp/README.md#troubleshooting).

Explorou os três tipos de capacidade e os respetivos limites. Regresse à
[lição anterior: Laboratório 2](../lab2/README.md), ou continue para
[Laboratório 4: Automatizar um fluxo de trabalho de desenvolvimento](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->