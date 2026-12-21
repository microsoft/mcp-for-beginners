# Armazene um catálogo em cache sem compartilhar os dados de um locatário

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermediário. **Tempo estimado:** 45–60 minutos, sem contar a configuração
e os downloads. Use CPython `3.13.17` e o `mcp` SDK `2.3.0`.

Antes de começar, conclua a [lição sobre paginação](../pagination/README.md).
Ela usa a mesma ideia de catálogo e os mesmos comandos.

Aprenda como um servidor informa aos clientes por quanto tempo um resultado permanece atualizado e quem pode
reutilizá-lo. Em seguida, veja o cliente SDK atender leituras repetidas usando o cache. O
executável [servidor](../../../../04-PracticalImplementation/caching/server.py) e o [cliente](../../../../04-PracticalImplementation/caching/client.py) usam o SDK oficial.
Uma versão [em TypeScript](typescript/README.md) executa os mesmos cenários com o
SDK de TypeScript.

## Objetivos de aprendizagem

- Defina `ttlMs` e `cacheScope` em um resultado, ou preencha-os com uma indicação geral do servidor.
- Preveja quais chamadas do cliente chegam ao servidor e quais são atendidas pelo cache,
  e comprove isso contando as solicitações.
- Escolha valores de `cache_mode` para uma única chamada: `use`, `refresh`, ou `bypass`.
- Mantenha resultados privados dentro de um contexto de autorização quando um armazenamento de cache for
  compartilhado.
- Invalide uma entrada ainda atualizada quando uma notificação de alteração chegar e nunca armazene em cache
  uma (solicitação de múltiplas viagens de ida e volta) com nova tentativa.
- Meça a estabilidade do prefixo do prompt separadamente da taxa de acertos do cache do catálogo.

## Por que usar cache?

Um cliente costuma solicitar a mesma lista ou recurso muitas vezes: antes de cada
interação com o modelo, depois de uma reconexão ou quando alguém abre um painel. Se a resposta
não mudou, cada solicitação desperdiça tempo e capacidade do servidor. A
[especificação de cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) permite que o servidor anexe duas indicações a um resultado completo:

| Campo | Significado | Exemplo nesta lição |
| --- | --- | --- |
| `ttlMs` | Por quantos milissegundos o cliente pode considerar o resultado atualizado. `0` significa que está desatualizado imediatamente. | Lista do catálogo: `60000`. Status ao vivo: `0`. |
| `cacheScope` | `"public"` se o resultado não tiver dados específicos do usuário, `"private"` se tiver. | Itens do catálogo: `public`. Perfil: `private`. |

Os servidores **devem** incluir essas indicações em resultados completos de
`server/discover`, os quatro métodos de listagem, e `resources/read`. Um resultado
`input_required` de uma
[troca de múltiplas viagens de ida e volta](../../03-GettingStarted/18-multi-round-trip/README.md)
não pode ser armazenado em cache.

### Um TTL não é um intervalo de consulta

Pense em `ttlMs` como uma data de validade, não como um despertador. O cliente verifica se os dados estão
atualizados quando precisa deles e busca novamente apenas se a cópia estiver desatualizada.
A especificação diz que os clientes **NÃO DEVEM** tratar o TTL como um intervalo de consulta
que aciona buscas automáticas em segundo plano. Implementações que decidirem
consultar periodicamente **DEVEM** aplicar aleatoriedade e recuo exponencial.

O teste de estado frio, aquecido e expirado verifica isso: quando uma entrada expira, a
contagem de solicitações não muda até seu código ler a entrada novamente.

## Execute o exemplo completo

Neste diretório, use Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

O cliente inicia o servidor como um subprocesso, lê alguns recursos mais de
uma vez e exibe o que recebeu. Cada resposta do servidor contém um número que
aumenta a cada leitura que chega ao servidor. Um número repetido significa que o
cliente atendeu aquela leitura pelo cache:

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

A saída real está recuada em mais linhas. Interprete-a assim:

- A segunda leitura do item é um acerto de cache, então repete a resposta 1.
- O status ao vivo tem `ttlMs: 0`, então ambas as leituras chegam ao servidor.
- A terceira leitura do perfil usa `cache_mode="refresh"`. Ela busca a resposta 5
  e a armazena, então a quarta leitura reutiliza a resposta 5.

Se o PowerShell bloquear a ativação, execute `.\.venv\Scripts\python.exe` no lugar de
em `python` cada comando.

## Entenda o servidor

[server.py](../../../../04-PracticalImplementation/caching/server.py) usa o SDK de baixo nível `Server` e define as indicações de duas
maneiras:

- **Indicação geral do servidor.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  preenche ambos os campos em cada `resources/list` página. A especificação exige que
  todas as páginas de uma lista usem o mesmo `cacheScope`, e uma indicação geral do servidor
  garante isso.
- **Valores por resultado.** O `resources/read` manipulador retorna `ttl_ms` e
  `cache_scope` em cada `ReadResourceResult`, porque cada URI precisa de
  valores diferentes. Um campo definido pelo manipulador sempre prevalece sobre uma
  indicação geral do servidor.

| Recurso | `ttlMs` | `cacheScope` | Motivo |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Igual para todos e raramente muda. |
| `account://profile` | `30000` | `private` | O conteúdo depende de quem está solicitando. |
| `status://live` | `0` | `private` | Muda a cada leitura. |
| `report://export` | `30000` | `private` | Primeiro solicita um formato por meio de uma troca de múltiplas viagens de ida e volta. O cliente nunca o armazena em cache, independentemente do que as indicações digam. |

`resources/list` retorna esses seis recursos de três em três, então a segunda
página tem o cursor `catalog-v1:3`. O texto do perfil e do relatório identifica o
solicitante que `build_server(caller=...)` recebe. Esse argumento representa
a identidade resolvida pelo middleware de autenticação; o padrão é "o usuário
conectado".

Escolha `public` somente quando o resultado não contiver nada específico do solicitante.
Um gateway ou proxy compartilhado pode fornecer um resultado público a qualquer usuário, mesmo que a
solicitação original tenha sido autenticada.

## Entenda o cliente

O SDK `Client` armazena em cache por padrão. `Client(server, mode="2026-07-28")` usa um
armazenamento privado em memória para esse cliente e respeita as indicações do servidor. Mantenha
fixo o contexto de autorização durante toda a vida útil do cliente, mesmo sem um
armazenamento compartilhado. Passe `cache=None` para desativar o cache.

O cliente armazena em cache apenas:

- A **primeira página** de `tools/list`, `prompts/list`, `resources/list`, e
  `resources/templates/list`. As páginas seguintes com cursor sempre chegam
  ao servidor. Um cursor de string vazia conta como cursor, não como a primeira
  página.
- `resources/read` resultados, indexados por URI.

Uma chamada que passa `meta` sempre chega ao servidor e depois substitui a
entrada em cache.

### Nunca armazene em cache uma nova tentativa de MRTR

Uma [troca de múltiplas viagens de ida e volta](../../03-GettingStarted/18-multi-round-trip/README.md)
responde a uma solicitação com `resultType: "input_required"`, depois o cliente tenta novamente
com `inputResponses` e `requestState`. A especificação diz que resultados
intermediários com `resultType: "input_required"` não podem ser armazenados em cache e não incluem indicações de
cache. Também diz que resultados produzidos ao tentar novamente uma solicitação pelo
mecanismo de solicitações de múltiplas viagens de ida e volta — isto é, solicitações que contêm
`inputResponses` ou `requestState`—**NÃO DEVEM** ser armazenados em cache, pois dependem de
dados que não fazem parte da chave do cache.

`report://export` demonstra o motivo. O resultado final contém `ttlMs: 30000` e
`cacheScope: "private"`, mas o texto depende do formato escolhido pelo usuário.
Se o cliente o armazenasse em cache apenas pela URI, a próxima leitura reutilizaria a
resposta anterior sem consultar novamente.

O cliente do SDK Python segue a regra automaticamente. Ele nunca armazena em cache um resultado
obtido por meio de `input_required`, e uma chamada iniciada com
`input_responses` ou `request_state` sempre chega ao servidor sem
ler ou gravar no cache. Cada rodada conta como uma solicitação real: duas
leituras de `report://export` chegam ao servidor quatro vezes.

### Escolha um modo de cache

Cada chamada que pode ser armazenada em cache aceita um `cache_mode`:

| `cache_mode` | Lê o cache? | Grava no cache? | Use quando |
| --- | --- | --- | --- |
| `"use"` (padrão) | Sim | Sim | Leituras normais. |
| `"refresh"` | Não | Sim | Você sabe que os dados mudaram, por exemplo, depois de uma gravação sua. |
| `"bypass"` | Não | Não | Você precisa de uma resposta atualizada pontual sem afetar o cache. |

### Quando as entradas são removidas

O TTL não é a única maneira de uma entrada ficar desatualizada. O cliente também remove:

- A primeira página de uma lista quando um cursor de continuação retorna `-32602`
  (`Invalid Params`). A especificação diz que, se um cursor se tornar
  inválido, o cliente **DEVE** descartar todas as páginas armazenadas em cache e buscar novamente desde
  o início.
- Uma lista ou recurso quando chega um evento de alteração correspondente em um
  `subscriptions/listen` fluxo. A
  [lição sobre assinaturas](../../03-GettingStarted/19-subscriptions/README.md)
  apresenta o próprio fluxo.

### Invalide ao receber uma notificação de alteração

A especificação diz que, quando uma notificação relevante é recebida enquanto uma
resposta em cache ainda está atualizada, a notificação **invalida** a resposta em cache
e ela deve ser considerada desatualizada imediatamente. Em `2026-07-28`, as notificações de alteração chegam por um
fluxo, então você só as recebe `subscriptions/listen` enquanto um bloco
está aberto. `client.listen(...)` está aberto.

No SDK Python, essa invalidação é **automática**. Você não escreve código de
remoção. Enquanto um fluxo de escuta estiver aberto, o cliente remove as entradas correspondentes
antes de seu loop receber o evento:

| Evento | Entradas removidas pelo SDK |
| --- | --- |
| Lista de ferramentas alterada | A `tools/list` primeira página armazenada em cache. |
| Lista de prompts alterada | A `prompts/list` primeira página armazenada em cache. |
| Lista de recursos alterada | As `resources/list` primeiras páginas armazenadas em cache. Uma alteração na lista não remove `resources/templates/list` as entradas. `resources/read` as entradas. |
| Recurso atualizado | A entrada em cache `resources/read` somente para essa URI. |

Assim, a próxima leitura após o evento chega ao servidor exatamente uma vez, e a
leitura seguinte volta a ser atendida pelo cache. Se você souber de uma alteração de outra forma,
como por meio de um webhook, passe `cache_mode="refresh"` na próxima leitura manualmente.

`build_server(bus=...)` conecta um `subscriptions/listen` manipulador a um barramento de eventos
em memória, para que os testes possam publicar uma alteração enquanto uma entrada ainda estiver
atualizada.

## Compartilhe um armazenamento de cache com segurança

Um gateway ou host multiusuário que compartilha um armazenamento precisa separar **os contextos de
autorização**, e não apenas os usuários. O mesmo sujeito pode ter escopos,
locatários, credenciais ou permissões efetivas diferentes. A especificação diz que caches privados
em cache **não devem** ser compartilhados entre contextos de autorização, inclusive entre
tokens de acesso diferentes.

O auxiliar `AuthorizationContext` em [client.py](../../../../04-PracticalImplementation/caching/client.py) cria uma partição
com base no emissor, sujeito, locatário, público-alvo, escopos efetivos, identidade da credencial
e revisão da política de autorização. Ele ordena os escopos antes de calcular o hash
dos campos, para que a ordem dos escopos não altere a partição.

Este exemplo de configuração executável usa **dados de teste**, e não
autenticação real. Em um aplicativo, preencha cada campo com dados confiáveis do middleware de autenticação e autorização depois que ele validar a credencial
e resolver as permissões efetivas:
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

- `partition` é obrigatório com um armazenamento personalizado. Nunca use somente o ID
  do principal nem confie em `clientInfo`, em um argumento de ferramenta ou em declarações de token não validadas para
  escolhê-lo. O cálculo do hash dos campos não valida credenciais nem concede permissões.
- `credential_id` é um identificador opaco atribuído por middleware confiável a
  uma credencial validada. Altere-o quando o token for rotacionado, mesmo que o sujeito
  e os escopos não mudem. Não coloque tokens de acesso nas chaves de cache nem nos logs.
- `policy_revision` muda quando a autorização efetiva muda, como em uma
  revogação de permissão sem um token novo. Este exemplo usa uma política baseada em escopos;
  inclua quaisquer outras funções ou declarações das quais sua política dependa, ou
  desative a reutilização do cache se não conseguir identificar contextos equivalentes com confiabilidade.
- Crie um novo `Client` com a nova partição sempre que **qualquer** um desses
  campos de contexto mudar, inclusive quando os escopos forem reduzidos para o mesmo sujeito.
  Não reutilize o cliente antigo após uma alteração de autorização.
- `target_id` identifica o servidor. É obrigatório com um armazenamento personalizado quando
  o servidor não é uma URL, por exemplo, um subprocesso stdio.

Autentique e autorize antes de consultar dados privados em cache. Um TTL
não prolonga a validade de uma credencial e `cacheScope` não substitui
os controles de acesso por recurso. O texto do perfil e os valores de contexto deste laboratório são
dados de teste; o laboratório não implementa um validador de token nem um serviço de permissões.

> [!WARNING]
> `share_public=True` fornece entradas que o servidor marcou `"public"` para cada
> partição que também o habilita. Habilite-o somente para servidores em que você confia para
> rotular os resultados corretamente. Um resultado privado rotulado incorretamente vazaria
> entre usuários. Entradas privadas nunca são compartilhadas, independentemente desta configuração.

## Contar as solicitações que chegam ao servidor

Um teste de cache que apenas inspeciona o estado do cliente pode passar mesmo que o cliente ainda
chame o servidor ou forneça os dados de um chamador a outro. O servidor deste laboratório
registra cada solicitação recebida por seus manipuladores, como `(method, cursor or
URI)` pares em `Counters.requests`. A implementação TypeScript mantém o mesmo registro
em `RequestLog`. Cada teste verifica esse registro e usa um relógio de teste
em vez de esperar o TTL expirar.

| Cenário | Solicitações que chegam ao servidor | Teste Python | Teste TypeScript |
| --- | --- | --- | --- |
| Leitura a frio | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Leitura aquecida dentro do TTL | mais 0 | Mesmo teste | Mesmo teste |
| Leitura após a expiração | mais 1 na próxima leitura. A expiração, por si só, não envia nada. | Mesmo teste | Mesmo teste |
| Cursores distintos | 1 para a primeira página e, em seguida, 1 para cada chamada de continuação, mesmo com um cursor repetido | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Cursor vazio `""` | 1, enviado como cursor. A primeira página em cache não é fornecida. | Mesmo teste Python, e [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Troca de chamador em um armazenamento compartilhado | 1 por contexto de autorização para o perfil privado, ou seja, 2 para dois chamadores. Nenhum deles vê a entrada do outro. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Lista de recursos alterada enquanto a lista ainda está válida | mais 1, uma única vez. Leituras posteriores voltam a ser aquecidas, e as entradas lidas permanecem em cache. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Recurso atualizado | mais 1 somente para esse URI | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| Troca de MRTR ou nova tentativa iniciada | A cada rodada, sempre: 2 por leitura concluída, 1 por nova tentativa iniciada | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

A [implementação TypeScript](typescript/README.md) tem algumas diferenças que você pode
ver nas contagens. O cliente percorre todas as páginas em uma chamada sem cursor
`listResources()` e armazena em cache a lista combinada, então uma lista a frio envia duas
solicitações aqui. Ele não remove as páginas em cache ao `-32602`, então o laboratório as atualiza
por conta própria. Ele também `readResource()` armazena em cache um resultado obtido por meio de
`input_required`, então o laboratório TypeScript executa as rodadas MRTR fora do cache.

### Medir a estabilidade do prefixo do prompt separadamente

Um acerto no cache do catálogo economiza uma solicitação MCP. O cache de prompt de um provedor de modelo
economiza outra coisa: reutiliza o trabalho somente quando o início do prompt é
exatamente igual, byte a byte, ao da última vez. São duas métricas diferentes, então
meça-as separadamente.

[client.py](../../../../04-PracticalImplementation/caching/client.py) renderiza o catálogo para um prompt de modelo com
`catalog_prompt_prefix()`. Ele mantém a ordem do servidor e omite
tudo o que muda a cada busca. Ao longo de cinco interações com o modelo (a frio, aquecida, expirada,
após uma alteração na lista e, em seguida, aquecida novamente),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
registra ambas as métricas:

| Métrica | Resultado ao longo de cinco interações | Motivo |
| --- | --- | --- |
| Taxa de acerto do cache do catálogo | 2 de 5 leituras da primeira página | A expiração e a alteração na lista forçam uma nova busca. |
| Prefixo de prompt estável | 1 prefixo distinto | O conteúdo do catálogo não mudou, então uma nova busca renderiza os mesmos bytes. |
| Prefixo com registro de data e hora da busca | 5 prefixos distintos | Um valor volátil impede a reutilização do cache de prompt, mesmo em caso de acerto no cache. |

Uma baixa taxa de acerto do catálogo não precisa prejudicar a reutilização do cache de prompt, e uma
taxa alta não a garante. Prática: renderize o texto voltado ao modelo usando
somente o conteúdo do catálogo, em uma ordem estável, e mantenha registros de data e hora e IDs de solicitação
fora do prefixo do prompt. O cache de prompt pertence ao provedor do modelo,
não ao MCP, e este laboratório não chama um modelo nem mede o cache de um provedor.

### Comprovar que o teste de isolamento pode falhar

Prática: depois de escrever um teste de isolamento, altere o código que ele protege e
verifique se o teste falha pelo motivo esperado. Em
[client.py](../../../../04-PracticalImplementation/caching/client.py), faça `cache_partition()` retornar a mesma string para
todos os contextos e, em seguida, execute:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Bob agora recebe o perfil de Alice em cache, e o teste falha. A saída
inclui:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Desfaça a alteração e execute o teste novamente antes de continuar. Um teste que ainda
passa com uma partição constante não comprova que os chamadores sejam mantidos separados.

## Validar o comportamento

Os [testes de cache](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) executam clientes reais do SDK contra este servidor. Eles usam um relógio de teste em vez de esperar. Eles
verificam que:
A dica da lista é respeitada até exatamente

- ter passado; depois disso, a lista é buscada novamente. `ttlMs` As páginas de continuação sempre chegam ao servidor, e um cursor obsoleto remove a
- primeira página em cache.
  , e
- `ttlMs: 0`, `refresh`funcionam conforme descrito na tabela acima. `bypass` Em um armazenamento compartilhado, um segundo principal busca novamente os resultados privados. Com
- habilitado em ambos os clientes, os resultados públicos são reutilizados, mas
  `share_public` os privados não.
  O mesmo sujeito reutiliza uma entrada privada somente com o mesmo contexto de
- autorização. Escopos reduzidos, uma credencial rotacionada, uma revisão de política alterada
  ou um locatário diferente forçam uma nova leitura, mesmo com
  Leituras a frio, aquecidas e após a expiração, cursores distintos, troca de chamador, alteração na lista, atualização de recurso e rodadas MRTR enviam exatamente as solicitações indicadas na `share_public=True`.
- tabela de contagem de solicitações
  A estabilidade do prefixo do prompt é medida separadamente da taxa de acerto do cache do catálogo: um prefixo ao longo de cinco interações, enquanto apenas duas delas acertam o cache.
  [O cliente documentado imprime a saída mostrada anteriormente.](#count-the-requests-that-reach-the-server).
- Os
  testes de paginação
- verificam que

um cursor vazio e um cursor omitido são tratados separadamente. [Neste diretório, execute a suíte Python:](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) Para executar os mesmos cenários em TypeScript, siga as instruções de
implementação TypeScript

Continue aprendendo

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

Verifique
[Um servidor retorna](typescript/README.md).

## para

**. Seu:** cliente deve chamar `ttlMs: 300000` a cada cinco minutos? Não. O TTL informa ao cliente por quanto `tools/list`tempo sua cópia permanece válida. Busque novamente quando precisar da lista e a
cópia estiver desatualizada. `tools/list` Em seguida, aprenda como os eventos de alteração substituem a consulta periódica na lição de
assinaturas
, ou

volte à
[implementação prática](../../03-GettingStarted/19-subscriptions/README.md)Proveniência das fontes
, e [e](../README.md).

## para a

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`implementação TypeScript `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` Especificação de cache `@modelcontextprotocol/server@2.4.0`
  e o [changelog de 2026-07-28](typescript/README.md).
- [Especificação de paginação](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  Especificação de paginação [Especificação de paginação](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Especificação de paginação](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->