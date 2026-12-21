# Implementação de servidor MCP

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilize CPython **3.13.17**, **mcp 2.3.0**, e o Inspector opcional **2.18.0**.
O [código-fonte partilhado](../../../../11-MCPServerHandsOnLabs/solution/server.py) utiliza a classe
de alto nível `MCPServer` .
Reserve 45–90 minutos, sem contar a configuração. Conclua [laboratório 04](../04-Database/README.md)
e configure o início de sessão restrito à base de dados para executar o cliente real. Os
testes de protocolo offline necessitam apenas da [configuração local](../solution/README.md#run-without-external-services).

## Objetivos de aprendizagem

- Crie um servidor MCP organizado com o SDK oficial atual.
- Integre a gestão de pools de ligações e o tratamento explícito de erros.
- Crie ferramentas de introspeção do esquema e de execução de consultas.
- Limite o contexto RLS a uma única operação.
- Adicione verificações de estado e observabilidade.
- Teste localmente e ligue-se a um anfitrião VS Code compatível.

## Leia os pontos de composição

A [fábrica do servidor](../../../../11-MCPServerHandsOnLabs/solution/server.py) aceita um `Repository`, um
`Embedder`e um `Principal`. Regista cinco ferramentas por uma ordem estável.
A aplicação de produção `main` cria essas dependências durante o ciclo de vida do SDK;
os testes injetam limites externos, mas continuam a utilizar o encaminhador real do SDK.

As duas importações principais, copiadas do código-fonte testado, são:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` tem âmbito por pedido. Fornece os metadados atuais do protocolo e
respostas de entrada. Não é o local para guardar uma seleção de loja do utilizador para futuras/chamadas
, e os respetivos auxiliares de notificação de registo do protocolo estão obsoletos desde
2026-07-28; para registar eventos, utilize o módulo do Python `logging` para stderr em vez disso.

`dependencies` Em [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) abre e fecha o pool asyncpg, a credencial Entra e o cliente HTTP. A inicialização rejeita funções de superutilizador e
as funções
`BYPASSRLS` de tempo de execução. Siga [o laboratório 04](../04-Database/README.md) para garantir
que a função também não é proprietária e tem apenas as permissões pretendidas.

## Descubra antes de chamar ferramentas

Execute [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py), não uma sequência de inicialização legada.
Utiliza `Client(..., mode="2026-07-28")` e envia explicitamente
`client.session.send_discover("2026-07-28")` antes de `client.call_tool`.
Valida a resposta com `types.DiscoverResult.model_validate`, adota
esse resultado e verifica se `client.session.protocol_version` é `2026-07-28`.
No SDK 2.3.0, o modo fixo pré-carrega a descoberta sintética: chamar
`client.session.discover()` por si só pode devolver essa cache sem contactar o
servidor. O envio explícito do pedido confirma o suporte efetivo do servidor.

O SDK cria metadados reservados por pedido e converte os campos Python em
snake_case para nomes do protocolo. As respostas bem-sucedidas no protocolo contêm
`resultType: "complete"`; as respostas MRTR contêm `resultType: "input_required"`.
As versões não suportadas falham com `-32022`, conforme observado pelo teste do protocolo.

Não adicione opções de inicialização de sessão à ligação/. Os argumentos de loja e data
são próprios de cada pedido. A aplicação utiliza deliberadamente stdio para um exercício local;
o Streamable HTTP remoto necessita do limite de
[autorização](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Execute a aplicação

Conclua a [configuração](../solution/README.md) e crie primeiro uma base de dados.
A partir de `solution`, com valores de ambiente fidedignos fornecidos:

```powershell
.\.venv\Scripts\python.exe client.py
```

Isto inicia o servidor como processo filho, faz a descoberta e solicita o
relatório de Seattle para `[2026-01-01, 2027-01-01)`. Com os dados de exemplo sintéticos,
o relatório inclui um casaco impermeável, duas unidades e uma receita de `"160.00"`. Os erros fazem com que
o cliente falhe, em vez de apresentar um resultado «bem-sucedido» vazio.

Para permitir que outro anfitrião inicie o processo, configure-o para executar `server.py`
com o mesmo ambiente virtual. Não imprima manualmente faixas ou dados de diagnóstico
em stdout; o transporte stdio controla stdout. Os registos são enviados para stderr.

## Inspecione o estado e as falhas

`health(store_id)` autoriza a loja e verifica a base de dados através do mesmo
percurso com transação delimitada utilizado pelas ferramentas de dados. Não é um ponto de acesso administrativo público sem autenticação.
de administração. `schema(store_id)` devolve metadados das/colunas das tabelas
visíveis para a função restrita, e não o conteúdo dos registos dos clientes.

Execute os testes de protocolo offline antes de ligar serviços externos:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

Os testes executam todas as ferramentas através do encaminhamento oficial do SDK e verificam o protocolo
stdio em separado. Não certificam que a base de dados esteja pronta para utilização em produção.

## Pratique

Trace o `sales_summary` decorador, o esquema, a validação dos argumentos e a verificação do principal
a chamada ao repositório e o resultado serializado. A partir de `solution`, execute o
teste existente de pedido inválido:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Inspecione o caso do intervalo de datas e confirme que o teste verifica que não são feitas chamadas a dependências.
Compare um erro de ferramenta com um erro de protocolo relativo a uma revisão não suportada.

Verifique a sua compreensão: um intervalo de datas inválido é um erro de ferramenta; uma versão de protocolo não suportada
é rejeitada no limite do protocolo com `-32022`.

## O que aprendeu

O SDK fornece os mecanismos do protocolo; o código da aplicação fornece
operações delimitadas e autorização. [Anterior: conceção da base de dados](../04-Database/README.md) |
[Seguinte: desenvolvimento de ferramentas](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->