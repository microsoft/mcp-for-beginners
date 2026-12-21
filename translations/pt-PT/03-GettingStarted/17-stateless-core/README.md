# Pedidos sem estado e identificadores explícitos

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Crie um cesto no servidor A e, em seguida, adicione um documento no servidor B. Um gateway simples com
alternância de pedidos distribui-os sem encaminhamento persistente. O cesto é
dados da aplicação, não uma sessão de protocolo.

## Objetivos de aprendizagem

- Descobrir um servidor através de STDIO e selecionar uma revisão de protocolo suportada.
- Enviar metadados independentes por pedido e os cabeçalhos de encaminhamento HTTP correspondentes.
- Passar um identificador emitido pelo servidor entre chamadas e autorizar cada utilização.
- Substituir Roots por um argumento de documento incluído na lista de permissões.
- Observar `resultType`, indicações de cache privadas e erros de versão na comunicação.

## Pré-requisitos

Conclua [o seu primeiro servidor](../01-first-server/README.md) e
[o seu primeiro cliente](../02-client/README.md). Escolha uma implementação local:

| Linguagem | Ambiente de execução | SDK fixado | Instruções |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solução em Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Pacotes modulares 2.4.0; adaptador Node 2.1.2 | [Solução em TypeScript](solution/typescript/README.md) |
| C# | SDK .NET 10.0.404, `net10.0` | `ModelContextProtocol` e integração do ASP.NET Core 2.4.1 | [Solução em# C](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (API moderna) | [Solução em Java](solution/java/README.md) |
| Rust | Rust 1.100.1, edição 2024 | `rmcp` 3.12.1 | [Solução em Rust](solution/rust/README.md) |

Não são necessários recursos na cloud, API de modelo nem credenciais privadas. As primeiras
versões estáveis do SDK com suporte estão documentadas na
[tabela de versões mínimas suportadas](../../working/mcp-2026-07-28-migration.md#sdk-support).
Estes exemplos fixam as versões mais recentes do repositório em vez de recuarem para essas
versões mínimas. Os cinco servidores passam as mesmas `test_protocol.py` e
`test_transcript.py` verificações de comunicação. As versões em Java e Rust abrangem apenas a
troca essencial: descoberta, por pedido `_meta`, `-32022`, ordenação `tools/list`,
e o identificador do cesto. Os ficheiros README indicam o que não abrangem.

## Executar o exercício

Na pasta da solução escolhida, siga os comandos de configuração. Execute primeiro o cliente:
este inicia um servidor STDIO real e testa a descoberta, em vez de presumir que uma
versão fixa do pacote garante compatibilidade. No modo HTTP, inicie o servidor num terminal
e execute o cliente com `--url http://127.0.0.1:8017/mcp` noutro.

O programa HTTP inicia dois servidores MCP independentes e um gateway num único
processo. Ambos os servidores partilham um armazenamento de aplicação limitado. O programa apresenta:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

O cliente cria um cesto e passa o seu `basket_id` imprevisível
`add_document` para `document: "guide"`com `guide`. O resultado inclui
; o Python também `Created on A; continued on B` (apresenta).
a ordem pode ser invertida
Os testes de protocolo confirmam que a criação e a continuação chegam a réplicas

diferentes em todas as linguagens. Cada pedido HTTP inclui `Mcp-Method`, `MCP-Protocol-Version`, e, para
`tools/call`, `Mcp-Name`. O gateway preserva estes cabeçalhos; o SDK verifica
que correspondem ao envelope JSON-RPC. Os metadados incluem a versão do protocolo, as capacidades
do cliente e as informações do cliente em **cada** chamada.

## Limites importantes

> [!WARNING]
> As cadeias públicas `Bearer local-alice` e `Bearer local-bob` são identidades didáticas, não autenticação de produção. Qualquer
> utilizador local que as conheça pode fazer-se passar por qualquer uma das identidades. Todos os servidores escutam apenas na interface de loopback, restringem Host
> e aceitam apenas
> cabeçalhos Origin de `http` ou `localhost` . As origens vazias, malformadas e outras são rejeitadas. Não exponha nem crie túneis para `127.0.0.1`.
> estes pontos de acesso.
> O limite do processo STDIO fornece a identidade fixa

Nem `local-process`.
nem um argumento de ferramenta estabelecem a identidade. Uma credencial didática HTTP `clientInfo` desconhecida é rejeitada antes do processador do SDK.
Um cesto pertence ao seu criador, expira após cinco minutos e contém apenas

chaves de documentos incluídas na lista de permissões. Outra identidade não pode utilizá-lo. Pense no
como um talão de levantamento, não como uma chave para o cesto de outra pessoa: indica
`basket_id` ao servidor a que cesto se refere, mas não prova que o pode utilizar. O
servidor verifica a identidade do autor do pedido em relação ao proprietário do cesto em cada chamada.
não é um caminho a abrir: é uma chave desconhecida. Repetir uma adição não cria
`../private.txt`
duplicados. O armazenamento contém, no máximo, 100 cestos ativos e desaparece quando o servidor é reiniciado.
Este exemplo

não é **um exemplo de persistência distribuída: processos separados precisariam de uma** base de dados partilhada com autorização e atualizações atómicas. A criação de um identificador
não é idempotente; não a repita cegamente após uma resposta incerta.
Observar a compatibilidade, o armazenamento em cache e as falhas

## Os resultados normais incluem

. Os resultados da descoberta `resultType: "complete"`da lista/expõem indicações de cache do SDK; este exercício mantém as listas de ferramentas em
. Não implementa uma cache nem garante isolamento de acertos na `ttlMs: 0`,
`cacheScope: "private"`cache. Nunca partilhe dados em cache específicos de um utilizador apenas porque o nome do método
é igual.
Os testes enviam uma revisão não suportada num novo processo STDIO e esperam

, e depois demonstram um pedido HTTP válido após uma rejeição da versão.
`-32022`O cliente Python também demonstra diretamente esta recuperação, só de leitura.
A negociação automática de TypeScript só permite
; C `2026-07-28`fixa essa revisão.# Nenhum deles recorre silenciosamente a uma negociação antiga.
Os mesmos testes verificam a ordenação estável das ferramentas, os metadados em falta

e cabeçalhos com nomes incompatíveis (`-32602`),
, a propriedade privada, os documentos não permitidos (`-32020`)chaves, adições repetidas e os metadados HTTP dos clientes SDK reais. Um
gravador de testes transparente encaminha os pedidos para os servidores SDK reais; não
substitui um servidor MCP simulado. Pedidos em blocos separados passam diretamente
pelo gateway, sem o gravador. Ao colocar um pedido em buffer, o gateway de
TypeScript remove os cabeçalhos de enquadramento recebidos, para que
enquadre a comunicação para o próximo salto. `fetch` Inspector e proveniência do código-fonte

## Utilize os comandos do Inspector 2.18.0 no README da linguagem. Selecione explicitamente

o modo moderno: o modo predefinido do Inspector é o antigo.
deve apresentar `tools/list` e
`create_basket` devolve um identificador. `add_document`; `tools/call create_basket` Um comando do Inspector inicia um novo processo STDIO, pelo que um identificador não persiste
entre invocações CLI separadas. Utilize o cliente SDK ou os testes para esse fluxo.
Fontes da API consultadas:

e

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` versão
  `src/mcp/server/mcpserver/server.py`
  ([código-fonte](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([código-fonte](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([Consulte as](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

regras de versionamento [e o](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
registo de funcionalidades obsoletas [As execuções registadas e as limitações constam do](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
relatório de migração [O que se segue](../../working/mcp-2026-07-28-migration.md).

## Continue com

a introdução de dados do utilizador em várias rondas [regresse ao](../18-multi-round-trip/README.md),
percurso de aprendizagem do módulo [, ou estude](../README.md#your-learning-path)clientes de fornecedores diretos
[para a integração com modelos.](../03-llm-client/README.md) mais adiante

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->