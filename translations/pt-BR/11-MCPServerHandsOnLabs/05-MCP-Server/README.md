# Implementação do servidor MCP

Esta lição tem como alvo [especificação do MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, e o Inspector opcional **2.18.0**.
O [código-fonte compartilhado](../../../../11-MCPServerHandsOnLabs/solution/server.py) usa a classe
de alto nível `MCPServer` classe.
Reserve de 45 a 90 minutos, sem incluir a configuração. Conclua [laboratório 04](../04-Database/README.md)
e configure o login restrito do banco de dados para executar o cliente real. Os
testes offline do protocolo precisam apenas da configuração [local](../solution/README.md#run-without-external-services).

## Objetivos de aprendizagem

- Crie um servidor MCP organizado com o SDK oficial atual.
- Integre o pool de conexões e o tratamento explícito de erros.
- Crie ferramentas de introspecção de esquema e execução de consultas.
- Limite o contexto de RLS a uma única operação.
- Adicione verificações de integridade e observabilidade.
- Teste localmente e conecte um host compatível do VS Code.

## Entenda os pontos de composição

A [fábrica do servidor](../../../../11-MCPServerHandsOnLabs/solution/server.py) aceita um `Repository`, um
`Embedder`, e um `Principal`. Ela registra cinco ferramentas em uma ordem estável.
A implementação de produção `main` constrói essas dependências durante o ciclo de vida do SDK;
os testes injetam limites externos, mas ainda usam o roteador real do SDK.

As duas importações principais, copiadas do código-fonte testado, são:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` tem escopo por solicitação. Ele fornece metadados atuais do protocolo e respostas de entrada MRTR. Não é um local para manter uma seleção de usuário
de loja para futuras/chamadas, e seus auxiliares de notificação de log do protocolo estão obsoletos desde
2026-07-28; registre usando o módulo
do Python para stderr. `logging` em

`dependencies` retail.py [abre e fecha o pool do asyncpg, a credencial do Entra e o cliente HTTP. A inicialização rejeita funções de superusuário e de](../../../../11-MCPServerHandsOnLabs/solution/retail.py) execução. Siga
o
`BYPASSRLS` laboratório 04 [para garantir que a função](../04-Database/README.md) também seja uma função não proprietária, com apenas as permissões pretendidas.
Descubra antes de chamar as ferramentas

## Execute

client.py [, não uma sequência legada de inicialização.](../../../../11-MCPServerHandsOnLabs/solution/client.py)Ele usa
e envia explicitamente `Client(..., mode="2026-07-28")` antes de
`client.session.send_discover("2026-07-28")` Ele valida a resposta com `client.call_tool`.
, adota `types.DiscoverResult.model_validate`esse resultado e verifica se
é `client.session.protocol_version` No SDK 2.3.0, o modo fixo pré-carrega a descoberta sintética: chamar `2026-07-28`.
sozinho pode retornar esse cache sem contatar o
`client.session.discover()` servidor. Enviar a solicitação explicitamente estabelece o suporte real do servidor.
O SDK cria metadados reservados por solicitação e serializa campos do Python

para nomes do protocolo. As respostas bem-sucedidas no fio contêm
snake_case ; as respostas MRTR contêm
`resultType: "complete"`Versões não compatíveis falham com `resultType: "input_required"`.
, conforme observado pelo teste no fio. `-32022`Não adicione opções de inicialização de conexão

e sessão. Os argumentos de loja e data/pertencem a cada solicitação. O aplicativo usa stdio deliberadamente para um exercício local;
o Streamable HTTP remoto precisa do limite de
autorização separado
[Execute o aplicativo](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Conclua a

configuração [e provisione primeiro um banco de dados.](../solution/README.md) Em
, com valores confiáveis fornecidos pelo ambiente: `solution`Isso inicia o servidor como um processo filho, faz a descoberta e solicita o relatório de

```powershell
.\.venv\Scripts\python.exe client.py
```

Seattle para
. Com os dados sintéticos de amostra, `[2026-01-01, 2027-01-01)`o relatório contém jaqueta de chuva, duas unidades e receita de
. Os erros fazem `"160.00"`o cliente falhar, em vez de imprimir um resultado vazio como se fosse "bem-sucedido".
Para permitir que outro host inicie o processo, configure-o para executar

com o mesmo ambiente virtual. Não imprima banners ou dados de diagnóstico manualmente em `server.py`
stdout; o transporte stdio controla o stdout. Os logs usam stderr.
Inspecione a integridade e as falhas

## autoriza a loja e verifica o banco de dados usando o mesmo caminho

`health(store_id)` com escopo de transação das ferramentas de dados. Não é um endpoint público de administração sem autenticação.
retorna metadados de tabela
e de coluna `schema(store_id)` visíveis para a função restrita, não o conteúdo dos registros dos clientes./Execute os testes offline do protocolo antes de conectar serviços externos:
Os testes executam cada ferramenta pelo roteamento oficial do SDK e verificam o protocolo stdio bruto de forma independente. Eles não certificam a prontidão do banco de dados em produção.

Exercite

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

Rastreie o
decorador, o esquema, a validação de argumentos, a verificação da entidade principal

## e a chamada ao repositório, além do resultado serializado. Em

, execute o `sales_summary` teste existente de solicitação inválida:
Inspecione o caso de intervalo de datas e confirme que o teste verifica se nenhuma dependência foi chamada. `solution`Compare um erro de ferramenta com um erro de protocolo para uma revisão incompatível.
Verifique sua compreensão: um intervalo de datas inválido é um erro de ferramenta; uma versão de protocolo incompatível é rejeitada no limite do protocolo com

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

O que você aprendeu
O SDK fornece os mecanismos do protocolo; o código do aplicativo fornece operações limitadas

e autorização.
Anterior: projeto do banco de dados `-32022`.

## Próximo: desenvolvimento de ferramentas

O SDK fornece os mecanismos do protocolo; o código do aplicativo fornece operações limitadas
e autorização. [Anterior: projeto do banco de dados](../04-Database/README.md) |
[Próximo: desenvolvimento de ferramentas](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->