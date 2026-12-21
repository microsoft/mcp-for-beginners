# Solicitações sem estado e identificadores explícitos

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Crie uma cesta no servidor A e, em seguida, adicione um documento no servidor B. Um gateway simples de
balanceamento round-robin alterna as solicitações sem roteamento persistente. A cesta é
um dado da aplicação, não uma sessão de protocolo.

## Objetivos de aprendizagem

- Descobrir um servidor por STDIO e selecionar uma revisão de protocolo compatível.
- Enviar metadados independentes por solicitação e cabeçalhos de roteamento HTTP correspondentes.
- Passar entre chamadas um identificador criado pelo servidor e autorizar cada uso.
- Substituir Roots por um argumento de documento em uma lista de permissões.
- Observar `resultType`, dicas de cache privadas e erros de versão na transmissão.

## Pré-requisitos

Conclua [seu primeiro servidor](../01-first-server/README.md) e
[seu primeiro cliente](../02-client/README.md). Escolha uma implementação local:

| Linguagem | Ambiente de execução | SDK fixado | Instruções |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solução em Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Pacotes modulares 2.4.0; adaptador Node 2.1.2 | [Solução em TypeScript](solution/typescript/README.md) |
| C# | SDK do .NET 10.0.404, `net10.0` | `ModelContextProtocol` e integração do ASP.NET Core 2.4.1 | [Solução em# C](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (API moderna) | [Solução em Java](solution/java/README.md) |
| Rust | Rust 1.100.1, edição 2024 | `rmcp` 3.12.1 | [Solução em Rust](solution/rust/README.md) |

Não são necessários recursos de nuvem, API de modelo ou credenciais privadas. As primeiras
versões estáveis de SDK com suporte estão documentadas na
[tabela de versões mínimas com suporte](../../working/mcp-2026-07-28-migration.md#sdk-support).
Estas amostras fixam os alvos mais recentes do repositório, em vez de retroceder até essas
versões mínimas. Todos os cinco servidores passam pelas mesmas verificações de `test_protocol.py` e
`test_transcript.py` transmissão. As versões em Java e Rust abrangem somente a troca
principal: descoberta, metadados por solicitação `_meta`, `-32022`, ordenação `tools/list`,
e o identificador da cesta. Os arquivos README listam o que não está incluído.

## Execute o exercício

Na pasta da solução escolhida, siga os comandos de configuração. Execute primeiro o cliente:
ele inicia um servidor STDIO real e testa a descoberta, em vez de presumir que uma
versão fixada de pacote comprova a compatibilidade. No modo HTTP, inicie o servidor em um terminal
e execute o cliente com `--url http://127.0.0.1:8017/mcp` em outro.

O programa HTTP inicia dois ouvintes MCP independentes e um gateway em um único
processo. Os dois ouvintes compartilham um armazenamento limitado da aplicação. Ele imprime:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

O cliente cria uma cesta e passa seu identificador imprevisível `basket_id` para
`add_document` com `document: "guide"`. A saída inclui `guide`; Python também
imprime `Created on A; continued on B` (a ordem pode ser invertida).
Os testes de protocolo confirmam que a criação e a continuação chegam a
réplicas diferentes em cada linguagem.

Cada solicitação HTTP inclui `Mcp-Method`, `MCP-Protocol-Version`, e, para
`tools/call`, `Mcp-Name`. O gateway preserva esses cabeçalhos; o SDK os verifica
em relação ao envelope JSON-RPC. Os metadados contêm a versão do protocolo, os recursos do cliente
e as informações do cliente em **cada** chamada.

## Limites importantes

> [!WARNING]
> As strings públicas `Bearer local-alice` e `Bearer local-bob` são identidades didáticas, não mecanismos de autenticação de produção.
> Qualquer usuário local que as conheça pode se passar por qualquer uma das identidades.
> Todos os ouvintes são vinculados ao loopback, restringem Host
> e aceitam somente cabeçalhos `http` Origin para `localhost` ou `127.0.0.1`.
> Origens vazias, malformadas e outras são rejeitadas. Não exponha nem crie túneis para
> esses endpoints.

O limite do processo STDIO fornece a identidade fixa `local-process`.
Nem `clientInfo` nem um argumento de ferramenta estabelecem a identidade. Uma credencial didática HTTP desconhecida
é rejeitada antes do manipulador do SDK.

Uma cesta pertence a quem a criou, expira após cinco minutos e contém apenas chaves de documentos
permitidas. Outra identidade não pode usá-la. Pense em
`basket_id` como um comprovante de retirada, não como uma chave para a cesta de outra pessoa: ele informa
ao servidor qual cesta você quer dizer, mas não comprova que você tem permissão para usá-la. O
servidor verifica a identidade do chamador em relação ao proprietário da cesta a cada chamada.
`../private.txt`
não é um caminho a ser aberto: é uma chave desconhecida. Repetir uma adição não cria duplicatas.
O armazenamento comporta no máximo 100 cestas ativas e desaparece quando o processo é reiniciado.

Este **não é** um exemplo de persistência distribuída: processos separados
precisariam de um banco de dados compartilhado com autorização e atualizações atômicas. A criação do identificador
não é idempotente; não a repita às cegas após uma resposta incerta.

## Observe a compatibilidade, o cache e as falhas

Os resultados normais incluem `resultType: "complete"`. Os resultados da listagem de/descoberta expõem
dicas de cache do SDK; neste exercício, as listas de ferramentas ficam em `ttlMs: 0`,
`cacheScope: "private"`. Ele não implementa um cache nem garante isolamento de acertos no cache
. Nunca compartilhe dados específicos de um chamador em cache só porque o nome do método
corresponde.

Os testes enviam uma revisão não compatível em um novo processo STDIO e esperam
`-32022`, depois demonstram uma solicitação HTTP válida após a rejeição da versão.
O cliente Python também demonstra diretamente essa recuperação somente de leitura.
A negociação automática do TypeScript permite apenas `2026-07-28`; C# fixa essa revisão.
Nenhum deles recorre silenciosamente a um handshake legado.

Os mesmos testes verificam a ordenação estável das ferramentas, metadados ausentes (`-32602`),
e cabeçalhos nomeados incompatíveis (`-32020`), propriedade privada, chaves de documentos
não permitidas, adições repetidas e os metadados HTTP dos clientes reais do SDK. Um
gravador de testes transparente encaminha as solicitações aos servidores reais do SDK; ele não
substitui um servidor MCP simulado. Solicitações separadas em blocos seguem diretamente
pelo gateway, sem o gravador. Ao armazenar uma solicitação em buffer, o gateway
TypeScript remove os cabeçalhos de enquadramento recebidos para que `fetch` os quadros da próxima etapa sejam enviados corretamente.

## Inspector e procedência do código-fonte

Use os comandos do Inspector 2.18.0 no README da linguagem. Selecione explicitamente o modo
moderno: o padrão do Inspector é o modo legado. `tools/list` deve mostrar
`create_basket` e `add_document`; `tools/call create_basket` retorna um identificador.
Um comando do Inspector inicia um novo processo STDIO, portanto um identificador não persiste
entre invocações separadas da CLI. Use o cliente do SDK ou os testes para esse fluxo.

Fontes fundamentadas da API:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` e
  `src/mcp/server/mcpserver/server.py`
  ([versão](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([código-fonte](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([código-fonte](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Consulte as [regras de versionamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
e o [registro de recursos obsoletos](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
As execuções registradas e as limitações estão no [relatório de migração](../../working/mcp-2026-07-28-migration.md).

## Próximos passos

Continue com [entrada do usuário em várias interações](../18-multi-round-trip/README.md),
volte ao [roteiro de aprendizagem do módulo](../README.md#your-learning-path), ou estude
[clientes de provedores diretos](../03-llm-client/README.md) para integração com modelos.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->