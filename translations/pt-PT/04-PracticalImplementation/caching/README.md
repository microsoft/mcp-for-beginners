# Colocar um catálogo em cache sem partilhar os dados de um inquilino

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermédio. **Tempo estimado:** 45–60 minutos, sem contar a configuração
e as transferências. Utilize CPython `3.13.17` e o `mcp` SDK oficial `2.3.0`.

Antes de começar, conclua a [lição sobre paginação](../pagination/README.md).
Utiliza a mesma ideia de catálogo e os mesmos comandos.

Saiba como um servidor informa os clientes durante quanto tempo um resultado permanece atualizado e quem o pode
reutilizar. Em seguida, veja o cliente SDK servir leituras repetidas a partir da cache. O
executável [servidor](../../../../04-PracticalImplementation/caching/server.py) e o [cliente](../../../../04-PracticalImplementation/caching/client.py) utilizam o SDK oficial.
Uma versão [em TypeScript](typescript/README.md) executa os mesmos cenários com o
SDK de TypeScript.

## Objetivos de aprendizagem

- Definir `ttlMs` e `cacheScope` num resultado, ou preenchê-los com uma indicação global do servidor.
- Prever que chamadas do cliente chegam ao servidor e quais são servidas a partir da cache,
  e demonstrá-lo contando os pedidos.
- Escolher valores de `cache_mode` para uma única chamada: `use`, `refresh`, ou `bypass`.
- Manter resultados privados dentro de um contexto de autorização quando uma cache é
  partilhada.
- Invalidar uma entrada ainda atualizada quando chega uma notificação de alteração e nunca colocar em cache
  uma (MRTR) com várias rondas de comunicação.
- Medir a estabilidade do prefixo do prompt separadamente da taxa de acertos da cache do catálogo.

## Porquê colocar em cache?

Um cliente pede muitas vezes a mesma lista ou recurso: antes de cada
interação do modelo, após uma reconexão ou quando um utilizador abre um painel. Se a resposta
não tiver mudado, cada pedido desperdiça tempo e capacidade do servidor. A
[especificação de colocação em cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) permite ao servidor anexar duas indicações a um resultado completo:

| Campo | Significado | Exemplo nesta lição |
| --- | --- | --- |
| `ttlMs` | Durante quantos milissegundos o cliente pode considerar o resultado atualizado. `0` significa desatualizado imediatamente. | Lista de catálogo: `60000`. Estado em direto: `0`. |
| `cacheScope` | `"public"` se o resultado não tiver dados específicos do utilizador, `"private"` se os tiver. | Itens do catálogo: `public`. Perfil: `private`. |

Os servidores **têm de** incluir estas indicações nos resultados completos de
`server/discover`, nos quatro métodos de listagem, e de `resources/read`. Um resultado
`input_required` proveniente de uma troca
[com várias rondas de comunicação](../../03-GettingStarted/18-multi-round-trip/README.md)
não pode ser colocado em cache.

### Um TTL não é um intervalo de consulta

Pense em `ttlMs` como uma data de validade, não como um despertador. O cliente verifica se os dados
estão atualizados quando precisa deles e volta a obtê-los apenas se a cópia estiver desatualizada.
A especificação diz que os clientes **NÃO DEVEM** tratar o TTL como um intervalo de consulta
que desencadeia atualizações automáticas em segundo plano. As implementações que optem por
consultar periodicamente **TÊM DE** aplicar aleatoriedade e recuo exponencial.

O teste a frio, a quente e após expiração verifica isto: quando uma entrada expira, a
contagem de pedidos não muda até o seu código voltar a ler a entrada.

## Executar o exemplo completo

A partir deste diretório, utilize Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

O cliente inicia o servidor como um subprocesso, lê alguns recursos mais do que
uma vez e imprime os resultados. Cada resposta do servidor contém um número que
aumenta a cada leitura que chega ao servidor. Um número repetido significa que o
cliente serviu essa leitura a partir da cache:

```json
{
  "supported_versions": ["2026-07-28"],
  "catalog": {"ttl_ms": 60000, "cache_scope": "public"},
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ]
}
```

A saída real está distribuída por mais linhas, com avanços. Interprete-a assim:

- A segunda leitura do item é um acerto da cache, pelo que repete a resposta 1.
- O estado em direto tem `ttlMs: 0`, por isso ambas as leituras chegam ao servidor.
- A terceira leitura do perfil utiliza `cache_mode="refresh"`. Obtém a resposta 5
  e guarda-a, pelo que a quarta leitura reutiliza a resposta 5.

Se o PowerShell bloquear a ativação, execute `.\.venv\Scripts\python.exe` em vez de
em `python` cada comando.

## Compreender o servidor

[server.py](../../../../04-PracticalImplementation/caching/server.py) utiliza o SDK de baixo nível `Server` e define indicações de duas
formas:

- **Indicação global do servidor.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  preenche ambos os campos em todas as `resources/list` páginas. A especificação exige que
  todas as páginas de uma lista utilizem o mesmo `cacheScope`, e uma indicação global do servidor
  garante isso.
- **Valores por resultado.** O `resources/read` processador devolve `ttl_ms` e
  `cache_scope` em cada `ReadResourceResult`, porque cada URI precisa de
  valores diferentes. Um campo definido pelo processador tem sempre precedência sobre uma
  indicação global.

| Recurso | `ttlMs` | `cacheScope` | Motivo |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Igual para todos e raramente muda. |
| `account://profile` | `30000` | `private` | O conteúdo depende de quem faz o pedido. |
| `status://live` | `0` | `private` | Muda em cada leitura. |
| `report://export` | `30000` | `private` | Pede um formato através de uma troca com várias rondas de comunicação. O cliente nunca o coloca em cache, sejam quais forem as indicações. |

`resources/list` devolve estes seis recursos em grupos de três, pelo que a segunda
página tem o cursor `catalog-v1:3`. O texto do perfil e do relatório identifica o
autor da chamada que `build_server(caller=...)` recebe. Esse argumento representa
a identidade que o seu middleware de autenticação resolve; o valor predefinido é «o
utilizador com sessão iniciada».

Escolha `public` apenas quando o resultado não contém nada específico do autor da chamada.
Um gateway ou proxy partilhado pode servir um resultado público a qualquer utilizador, mesmo que o
pedido original tenha sido autenticado.

## Compreender o cliente

O SDK `Client` coloca elementos em cache por predefinição. `Client(server, mode="2026-07-28")` utiliza um armazenamento em memória
privado para esse cliente e respeita as indicações do servidor. Mantenha
fixo o respetivo contexto de autorização durante toda a vida útil do cliente, mesmo sem um
armazenamento partilhado. Passe `cache=None` para desativar a colocação em cache.

O cliente só coloca em cache:

- A **primeira página** de `tools/list`, `prompts/list`, `resources/list`, e
  `resources/templates/list`. As páginas de continuação com um cursor chegam sempre
  ao servidor. Um cursor de cadeia vazia conta como cursor, não como primeira
  página.
- `resources/read` resultados, indexados por URI.

Uma chamada que passe `meta` chega sempre ao servidor e, em seguida, substitui a
entrada em cache.

### Nunca coloque em cache uma repetição MRTR

Uma [troca com várias rondas de comunicação](../../03-GettingStarted/18-multi-round-trip/README.md)
responde a um pedido com `resultType: "input_required"`, depois o cliente repete o pedido
com `inputResponses` e `requestState`. A especificação diz que os resultados
intermédios com `resultType: "input_required"` não podem ser colocados em cache e não incluem indicações de
colocação em cache. Também diz que os resultados produzidos ao repetir um pedido através do
mecanismo de pedidos com várias rondas de comunicação, ou seja, pedidos que contêm
`inputResponses` ou `requestState`—**NÃO PODEM** ser colocados em cache, pois dependem de
entradas que não fazem parte da chave da cache.

`report://export` mostra porquê. O resultado final contém `ttlMs: 30000` e
`cacheScope: "private"`, mas o texto depende do formato escolhido pelo utilizador.
Se o cliente o colocasse em cache apenas com base no URI, a leitura seguinte reutilizaria a
resposta anterior sem voltar a perguntar.

O cliente do SDK de Python segue esta regra por si. Nunca coloca em cache um resultado
obtido através de `input_required`, e uma chamada que inicialize com
`input_responses` ou `request_state` chega sempre ao servidor sem
ler nem escrever na cache. Cada ronda conta como um pedido real: duas
leituras de `report://export` chegam ao servidor quatro vezes.

### Escolher um modo de cache

Cada chamada elegível para cache aceita um `cache_mode`:

| `cache_mode` | Lê da cache? | Escreve na cache? | Utilização |
| --- | --- | --- | --- |
| `"use"` (predefinido) | Sim | Sim | Leituras normais. |
| `"refresh"` | Não | Sim | Sabe que os dados mudaram, por exemplo, após uma escrita sua. |
| `"bypass"` | Não | Não | Precisa de uma resposta atualizada pontual sem afetar a cache. |

### Quando as entradas são removidas

Um TTL não é a única forma de uma entrada ficar desatualizada. O cliente também remove entradas:

- A primeira página de uma lista quando um cursor de continuação devolve `-32602`
  (`Invalid Params`). A especificação diz que, se um cursor ficar
  inválido, o cliente **DEVE** descartar todas as páginas em cache e voltar a obter os dados
  desde o início.
- Uma lista ou recurso quando chega um evento de alteração correspondente num
  `subscriptions/listen` fluxo. A
  [lição sobre subscrições](../../03-GettingStarted/19-subscriptions/README.md)
  mostra o próprio fluxo.

### Invalidar perante uma notificação de alteração

A especificação diz que, quando é recebida uma notificação relevante enquanto uma
resposta em cache ainda está atualizada, a notificação **invalida** a resposta
em cache, que deve ser considerada imediatamente desatualizada. Em `2026-07-28`, as notificações de alteração
chegam através de um `subscriptions/listen` fluxo, pelo que só as recebe
enquanto um bloco `client.listen(...)` está aberto.

No SDK de Python, esta invalidação é **automática**. Não tem de escrever código para
remover entradas. Enquanto um fluxo de escuta estiver aberto, o cliente remove as entradas correspondentes
antes de o ciclo receber o evento:

| Evento | Entradas removidas pelo SDK |
| --- | --- |
| Lista de ferramentas alterada | A `tools/list` primeira página em cache. |
| Lista de prompts alterada | A `prompts/list` primeira página em cache. |
| Lista de recursos alterada | As `resources/list` primeiras páginas em cache. Uma alteração à lista não remove entradas `resources/templates/list` em cache. `resources/read` de recursos. |
| Recurso atualizado | A `resources/read` entrada em cache apenas para esse URI. |

Assim, a leitura seguinte ao evento chega ao servidor exatamente uma vez, e a
leitura posterior volta a ser servida a partir da cache. Se souber de uma alteração por outro meio,
como um webhook, passe `cache_mode="refresh"` na leitura seguinte.

`build_server(bus=...)` liga um `subscriptions/listen` processador a um
barramento de eventos em memória, para que os testes possam publicar uma alteração enquanto uma entrada
ainda está atualizada.

## Partilhar um armazenamento de cache em segurança

Um gateway ou anfitrião multiutilizador que partilhe um armazenamento tem de separar os **contextos de
autorização,**, não apenas os utilizadores. O mesmo sujeito pode ter âmbitos,
inquilinos, credenciais ou permissões efetivas diferentes. A especificação diz que as caches
privadas **não podem** ser partilhadas entre contextos de autorização, incluindo
tokens de acesso diferentes.

O `AuthorizationContext` auxiliar em [client.py](../../../../04-PracticalImplementation/caching/client.py) cria uma partição
a partir do emissor, sujeito, inquilino, público-alvo, âmbitos efetivos, identidade da credencial
e revisão da política de autorização. Ordena os âmbitos antes de calcular o hash
dos campos, pelo que a ordem dos âmbitos não altera a partição.

Este exemplo de configuração executável utiliza **dados de teste,**, não
autenticação real. Numa aplicação, preencha todos os campos a partir de middleware de autenticação
e autorização fidedigno, depois de este validar a credencial
e resolver as permissões efetivas:

```python
from mcp.client.caching import CacheConfig, InMemoryResponseCacheStore
from client import AuthorizationContext

context = AuthorizationContext(
    issuer="https://issuer.example",
    subject="alice",
    tenant="team-a",
    audience="https://contoso.example/mcp",
    scopes=frozenset({"profile:read"}),
    credential_id="fixture-credential-1",
    policy_revision="fixture-policy-1",
)
store = InMemoryResponseCacheStore()
cache = CacheConfig(
    store=store,
    partition=context.cache_partition(),
    target_id="https://contoso.example/mcp",
)
```

- `partition` é obrigatório com um armazenamento personalizado. Nunca utilize apenas o ID do
  principal, nem confie em `clientInfo`, num argumento de ferramenta ou em afirmações de token não validadas para
  o escolher. Calcular o hash dos campos não valida credenciais nem concede permissões.
- `credential_id` é um identificador opaco atribuído por middleware fidedigno a
  uma credencial validada. Altere-o quando o token for rodado, mesmo que o sujeito
  e os âmbitos não mudem. Não inclua tokens de portador nas chaves da cache nem nos registos.
- `policy_revision` muda quando a autorização efetiva muda, por exemplo,
  após a revogação de uma permissão sem um novo token. Este exemplo utiliza uma política baseada em âmbitos;
  inclua quaisquer funções ou afirmações adicionais das quais a sua política dependa, ou
  desative a reutilização da cache se não conseguir identificar contextos equivalentes de forma fiável.
- Crie um novo `Client` com a nova partição sempre que **qualquer** um destes
  campos de contexto mudar, incluindo a redução dos âmbitos para o mesmo sujeito.
  Não reutilize o cliente antigo após uma alteração de autorização.
- `target_id` identifica o servidor. É obrigatório com um armazenamento personalizado quando
  o servidor não é um URL, por exemplo, um subprocesso stdio.

Autentique e autorize antes de procurar dados privados em cache. Um TTL
não prolonga a validade de uma credencial e `cacheScope` não substitui
os controlos de acesso por recurso. O texto do perfil e os valores de contexto deste laboratório são
dados de teste; o laboratório não implementa um validador de tokens nem um serviço de permissões.

> [!WARNING]
> `share_public=True` serve entradas que o servidor marcou `"public"` a todas as
> partições que também o ativem. Ative esta opção apenas para servidores em que confia para
> identificarem corretamente os respetivos resultados. Um resultado privado mal identificado seria divulgado
> entre utilizadores. As entradas privadas nunca são partilhadas, seja qual for esta definição.

## Contar os pedidos que chegam ao servidor

Um teste de cache que apenas inspecione o estado do cliente pode passar mesmo que o cliente continue a
chamar o servidor ou a servir os dados de um utilizador a outro. O servidor do laboratório
regista todos os pedidos recebidos pelos respetivos handlers, como `(method, cursor or
URI)` pares em `Counters.requests`. A versão TypeScript mantém o mesmo registo
em `RequestLog`. Cada teste verifica esse registo e utiliza um relógio de teste
em vez de esperar que o TTL expire.

| Cenário | Pedidos que chegam ao servidor | Teste Python | Teste TypeScript |
| --- | --- | --- | --- |
| Leitura a frio | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Leitura em cache dentro do TTL | mais 0 | Mesmo teste | Mesmo teste |
| Leitura após expiração | mais 1 na leitura seguinte. A expiração, por si só, não envia nada. | Mesmo teste | Mesmo teste |
| Cursores distintos | 1 para a primeira página e, depois, 1 por cada chamada de continuação, mesmo para um cursor repetido | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Cursor vazio `""` | 1, enviado como cursor. Não é servida a primeira página em cache. | Mesmo teste Python, e [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Mudança de utilizador num armazenamento partilhado | 1 por contexto de autorização para o perfil privado, ou seja, 2 para dois utilizadores. Nenhum deles vê a entrada do outro. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| A lista de recursos foi alterada enquanto a lista ainda estava atualizada | mais 1, uma única vez. As leituras seguintes voltam a ser servidas a partir da cache e as entradas lidas continuam em cache. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Recurso atualizado | mais 1 apenas para esse URI | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| Troca MRTR ou nova tentativa com dados preparados | Em todas as rondas, sempre: 2 por leitura concluída, 1 por nova tentativa com dados preparados | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

A [versão TypeScript](typescript/README.md) tem algumas diferenças que pode
ver nas contagens. O cliente percorre todas as páginas numa
`listResources()` chamada sem cursor e coloca a lista combinada em cache, pelo que uma lista fria envia dois
pedidos neste caso. Não expulsa as páginas em cache quando ocorre `-32602`, pelo que o laboratório atualiza-as
por si. Também `readResource()` coloca em cache um resultado obtido através de
`input_required`, pelo que o laboratório TypeScript executa as rondas MRTR fora da cache.

### Medir separadamente a estabilidade do prefixo do prompt

Um acerto na cache do catálogo poupa um pedido MCP. A cache de prompts de um fornecedor de modelos
poupa outra coisa: reutiliza trabalho apenas quando o início do prompt é
exatamente igual, byte a byte, ao da última vez. São duas métricas diferentes, por isso
meça-as separadamente.

[client.py](../../../../04-PracticalImplementation/caching/client.py) apresenta o catálogo para um prompt do modelo com
`catalog_prompt_prefix()`. Mantém a ordem do servidor e exclui
tudo o que muda a cada obtenção. Ao longo de cinco interações com o modelo (a frio, em cache, após expiração,
após uma alteração da lista e, depois, novamente em cache),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
regista ambas as métricas:

| Métrica | Resultado ao longo de cinco interações | Motivo |
| --- | --- | --- |
| Taxa de acertos na cache do catálogo | 2 em 5 leituras da primeira página | A expiração e a alteração da lista obrigam ambas a obter os dados novamente. |
| Prefixo estável do prompt | 1 prefixo distinto | O conteúdo do catálogo não mudou, pelo que uma nova obtenção apresenta os mesmos bytes. |
| Prefixo com um carimbo temporal de obtenção | 5 prefixos distintos | Um valor variável impede a reutilização da cache de prompts, mesmo quando há um acerto na cache. |

Uma taxa baixa de acertos na cache do catálogo não tem necessariamente de impedir a reutilização da cache de prompts, e uma
taxa alta não a garante. Prática: apresente o texto destinado ao modelo apenas a partir do conteúdo do catálogo, numa
ordem estável, e mantenha os carimbos temporais e os IDs dos pedidos fora do prefixo do prompt. A colocação de prompts em cache é da responsabilidade do fornecedor do modelo,
não do MCP, e este laboratório não chama nenhum modelo nem mede a cache de um fornecedor.
não do MCP, e este laboratório não chama nenhum modelo nem mede a cache de um fornecedor.

### Comprovar que o teste de isolamento consegue falhar

Prática: depois de escrever um teste de isolamento, altere o código que este protege e
verifique se o teste falha pelo motivo esperado. Em
[client.py](../../../../04-PracticalImplementation/caching/client.py), faça com que `cache_partition()` devolva a mesma cadeia para
todos os contextos e, depois, execute:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Bob recebe agora o perfil de Alice em cache e o teste falha. O resultado
inclui:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Reverta a alteração e volte a executar o teste antes de continuar. Um teste que continua a
passar com uma partição constante não prova que os utilizadores são mantidos separados.

## Validar o comportamento

Os [testes de cache](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) utilizam clientes reais do SDK
com este servidor. Utilizam um relógio de teste em vez de esperar. Verificam
que:

- A indicação da lista é respeitada até terem decorrido exatamente `ttlMs` , altura em que os dados são obtidos novamente.
- As páginas de continuação chegam sempre ao servidor e um cursor desatualizado expulsa a
  primeira página em cache.
- `ttlMs: 0`, `refresh`, e `bypass` comportam-se como descrito na tabela acima.
- Num armazenamento partilhado, um segundo principal obtém novamente os resultados privados. Com
  `share_public` ativado em ambos os clientes, os resultados públicos são reutilizados, mas
  os privados não.
- O mesmo sujeito reutiliza uma entrada privada apenas com o mesmo contexto de
  autorização. Âmbitos reduzidos, uma credencial substituída, uma revisão de política alterada
  ou um inquilino diferente obrigam, cada um, a uma nova leitura, mesmo com `share_public=True`.
- Leituras a frio, em cache e após expiração, cursores distintos, mudança de utilizador, alteração da lista, atualização de um recurso e rondas MRTR enviam exatamente os pedidos indicados na
  tabela de contagem de pedidos
  [tabela de contagem de pedidos](#count-the-requests-that-reach-the-server).
- A estabilidade do prefixo do prompt é medida separadamente da taxa de
  acertos na cache do catálogo: um prefixo ao longo de cinco interações, embora apenas duas delas tenham acertado na cache.
- O cliente documentado apresenta o resultado mostrado anteriormente.

Os [testes de paginação](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) verificam que
um cursor vazio e a omissão de um cursor são tratados separadamente.

Execute a suite Python a partir deste diretório:

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

Para executar os mesmos cenários em TypeScript, siga a
[versão TypeScript](typescript/README.md).

## Continuar a aprender

**Verifique:** Um servidor devolve `ttlMs: 300000` a cada `tools/list`. O seu
cliente deve chamar `tools/list` de cinco em cinco minutos? Não. O TTL indica durante quanto
tempo a cópia do cliente se mantém atualizada. Volte a obter a lista quando precisar dela e a
cópia estiver desatualizada.

A seguir, saiba como os eventos de alteração substituem a sondagem na lição sobre
[subscrições](../../03-GettingStarted/19-subscriptions/README.md), ou
regresse à [implementação prática](../README.md).

## Proveniência das fontes

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`, e `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` e `@modelcontextprotocol/server@2.4.0`
  para a [versão TypeScript](typescript/README.md).
- [Especificação de cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  e o [registo de alterações de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Especificação de paginação](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->