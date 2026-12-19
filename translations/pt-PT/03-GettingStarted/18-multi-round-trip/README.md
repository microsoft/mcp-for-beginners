# Entrada do utilizador com várias rondas

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Peça a um utilizador que escolha um estilo de nota sem manter o pedido original da ferramenta
aberto. O servidor devolve `input_required`; o cliente obtém uma decisão e
repete o pedido com um novo ID de pedido. A ferramenta apenas pré-visualiza texto: não chama um
modelo, não guarda um ficheiro nem executa uma ação no mundo real.

## Objetivos de aprendizagem

- Anunciar a elicitação por formulário nas capacidades do cliente em cada pedido.
- Reconhecer `input_required`, `inputRequests`e `requestState`.
- Devolver o estado sem alterações com `inputResponses` e um novo ID JSON-RPC.
- Tratar respostas de aceitação, recusa, cancelamento, respostas malformadas e estado expirado.
- Associar uma continuação ao autor do pedido e aos argumentos sem alegar que impede
  a repetição ou que a entrada do utilizador equivale a autorização.
- Rejeitar um `resultType` que o cliente não reconhece, em vez de o considerar
  concluído.
- Recolher um segredo com elicitação no modo URL: mostrar o destino exato, pedir
  consentimento, nunca pré-obter o URL e repetir o pedido original para obter o resultado.

## Pré-requisitos

Conclua [a lição sobre o cliente](../02-client/README.md) e
[pedidos sem estado](../17-stateless-core/README.md). Escolha uma implementação:

| Linguagem | Ambiente de execução | SDK fixado | Instruções |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solução em Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Pacotes modulares 2.4.0; adaptador Node 2.1.2 | [Solução em TypeScript](solution/typescript/README.md) |
| C# | SDK .NET 10.0.404, `net10.0` | `ModelContextProtocol` e integração ASP.NET Core 2.4.1 | [Solução em C# solução](solution/dotnet/README.md) |

Não são necessários recursos na cloud nem credenciais de modelo. Estes são os
alvos de versão fixados no repositório, não as primeiras versões com suporte; consulte a
[tabela de versões mínimas com suporte](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java tem apenas um cliente no modo URL; consulte
[Exercício de paridade (Java)](#parity-exercise-java). Rust não está implementado aqui;
a sua ausência não constitui prova de uma limitação das funcionalidades do SDK.

## Execute e observe a troca

Siga o README da sua linguagem. Por predefinição, o cliente inicia um servidor STDIO real.
Para HTTP, inicie o servidor com `--http`e, em seguida, passe
`--url http://127.0.0.1:8018/mcp` ao cliente.

| Etapa | Comportamento real |
| --- | --- |
| Antes da entrada | O cliente chama `preview_note` com `topic: "MCP"` e metadados de capacidade de elicitação por formulário. |
| É necessária entrada | O servidor conclui esse pedido com `resultType: "input_required"`, um pedido de entrada `style` cujo método é `elicitation/create`e estado de continuação protegido. |
| Decisão do utilizador | O cliente pede `brief`, `detailed`, `decline`ou `cancel`. Uma entrada não reconhecida não é aprovação. Não é enviado nenhum pedido do servidor para o cliente. |
| Repetição | O cliente chama a mesma ferramenta com os mesmos argumentos, um novo ID JSON-RPC, o valor exato `requestState`e `inputResponses.style`. Todos os metadados necessários são enviados novamente. |
| Conclusão | O servidor valida o estado e a resposta e, em seguida, devolve `resultType: "complete"`. A aceitação `brief` produz `brief note about MCP`; a recusa/e o cancelamento produzem um resultado de erro sem nota. |

Python e TypeScript mostram explicitamente as duas chamadas. C# usa o
processador de elicitação e a repetição automática do respetivo SDK; os testes ao protocolo confirmam o novo ID,
o estado inalterado, os argumentos e a resposta de entrada, em vez de os presumirem.

O pedido de entrada sem essa capacidade devolve `-32021`. Python e C#
verificam-na explicitamente em cada chamada de ferramenta. O auxiliar de elicitação do TypeScript verifica-a
ao devolver um pedido de entrada, incluindo uma nova solicitação após a ausência de resposta.
Não exige elicitação para devolver uma pré-visualização já concluída. Os três
clientes SDK continuam a anunciar a capacidade de formulário nas respetivas repetições.

### Verifique `resultType` antes de agir

O [protocolo básico](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
estabelece três regras para os resultados:

- Um resultado **TEM DE** incluir `resultType`. Um servidor na revisão 2026-07-28
  que o omita enviou um resultado inválido.
- Um `resultType` valor que o cliente não reconheça **TEM DE** ser considerado
  inválido. O conjunto suportado inclui os valores principais, `complete` e
  `input_required`, além dos valores das extensões anunciadas através das
  capacidades. Este cliente não anuncia nenhuma.
- Os clientes **TÊM DE** considerar um `resultType` ausente `complete` como
  apenas para
  compatibilidade com versões anteriores dos servidores nas revisões anteriores do protocolo, que

não enviam o campo. `resultType` O SDK Python rejeita um resultado de ferramenta sem
numa ligação 2026-07-28, mas aceita uma cadeia desconhecida, como `"mystery"`. Os clientes Python
colmatam essa lacuna com uma pequena `known()` verificação que gera um erro
em vez de apresentar um resultado. `test_result_type.py` demonstra ambos os casos com o
servidor real.

## Proteja o estado de continuação

> [!WARNING]
> O modo HTTP utiliza identidades de demonstração públicas `Bearer local-alice` e
> `Bearer local-bob`. Não constituem autenticação de produção: outro utilizador local
> pode fazer-se passar por qualquer uma delas. Os servidores vinculam-se ao loopback, restringem o Host
> e rejeitam cabeçalhos Origin do browser. Não os exponha nem crie túneis para eles.

O servidor deriva a identidade neste limite local, nunca de `clientInfo`
nem de um argumento da ferramenta. O STDIO utiliza o limite do processo e `local-process`.
As implementações de produção precisam de credenciais validadas de forma independente e de
autorização por chamada.

| Implementação | Proteção do estado |
| --- | --- |
| Python | `RequestStateSecurity` com uma chave aleatória local ao processo, expiração, associação ao pedido do SDK e uma função de retorno de chamada para associar o autor do pedido. |
| TypeScript | `createRequestStateCodec` com uma chave aleatória e expiração; associação assinada do método/e do autor do pedido, bem como valores protegidos do tópico da ferramenta/verificados na repetição. O token é assinado, **não cifrado**. |
| C# | Proteção de dados efémera do ASP.NET Core, com duração limitada; autor do pedido, método, ferramenta e tópico protegidos e verificados na repetição. Não são gravadas chaves no perfil do utilizador. |

O estado expira após dez minutos. Os testes definem `SAMPLE_STATE_TTL_SECONDS=1` como
para testar a expiração sem uma longa espera. Todas as implementações perdem as respetivas chaves ao
reiniciar. Uma implementação real com várias instâncias precisa de chaves partilhadas com segurança e de um
limite de identidade consistente.

Mantenha os tokens opacos para os clientes e não inclua segredos neles. A integridade e a
expiração não tornam um token utilizável uma única vez. O teste repete deliberadamente uma
continuação válida e recebe a mesma pré-visualização inofensiva. Uma ferramenta que altere dados precisaria de
idempotência duradoura associada ao autor do pedido ou de consumo transacional de um nonce.
A validação da entrada e o consentimento do utilizador não substituem a autorização.

## Verifique o comportamento

Cada linguagem executa os mesmos cinco testes com o respetivo servidor SDK real. Estes abrangem
ambos os transportes, clientes SDK reais, capacidades declaradas, aceitação/recusa/
cancelamento, estilos inválidos, respostas em falta, adulteração, alterações ao autor do pedido/e ao tópico,
expiração e repetição segura. Um gravador HTTP de encaminhamento verifica o novo ID de repetição do cliente SDK e a reprodução exata do estado. Os testes fornecem respostas determinísticas apenas
ao cliente iniciado pelo teste; o cliente normal aguarda pela escolha do utilizador.
Utilize o Inspector 2.18.0 no modo moderno para descobrir cada servidor e listar

As verificações registadas do Inspector 2.17.0 abrangeram `preview_note`.
a descoberta de ferramentas, **não a conclusão interativa MRTR**, ; utilize o cliente SDK ou os testes para a troca completa de entrada.
Os testes HTTP só começam depois de o servidor responder a um pedido real

. O auxiliar partilhado `server/discover`
repete o pedido com recuos progressivos durante até `readiness.py` 20
segundos e, em seguida, falha com o último erro, para que uma máquina lenta não provoque uma
falha falsa. Os servidores também começam a escutar antes de apresentarem o respetivo URL.

## Peça informações no browser sem expor credenciais

Um formulário é como responder em voz alta à pergunta de um rececionista: o rececionista
ouve a sua resposta e transmite-a. O modo URL é como o rececionista indicar-lhe
uma cabine privada que pertence ao banco. Introduz o PIN na
cabine, e o rececionista nunca o ouve. Quando regressa, o
rececionista pergunta novamente ao banco, que informa se concluiu.

Neste laboratório, o rececionista é o cliente MCP, a cabine é uma pequena página alojada pelo
servidor em `127.0.0.1`e perguntar novamente corresponde a repetir a chamada da ferramenta original
. A `demo_forecast` ferramenta precisa de uma chave API fictícia antes de devolver uma
previsão fictícia. A chave nunca chega ao cliente, aos respetivos registos nem a um modelo.
Esta parte está implementada apenas em Python.

### Escolha o modo formulário ou URL

| | Modo formulário (`preview_note`) | Modo URL (`demo_forecast`) |
| --- | --- | --- |
| O servidor envia | `mode: "form"`, `message`e `requestedSchema` | `mode: "url"`, `message`e `url`; sem campos |
| A pessoa responde | Na própria interface do cliente | Na página do servidor, num browser |
| O cliente devolve | `accept` com `content`, `decline`, ou `cancel` | `accept` (apenas consentimento), `decline`, ou `cancel`; sem conteúdo |
| Quem vê a resposta | O cliente e, em seguida, o servidor | Apenas o servidor |
| Utilização | Escolhas não sensíveis, como um estilo de nota | Palavras-passe, chaves API, tokens de acesso, credenciais de pagamento |
| Adesão do cliente | `elicitation.form` (um objeto `elicitation` vazio também significa formulário) | `elicitation.url` |

> [!IMPORTANT]
> Os servidores **NÃO PODEM** utilizar o modo formulário para pedir palavras-passe, chaves API, tokens de acesso
> ou credenciais de pagamento e **TÊM** de utilizar o modo URL para esses dados
> ([Elicitação: modelo de interação do utilizador](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Nunca adicione um campo de palavra-passe a um formulário, nem mesmo numa demonstração.

### Siga a troca

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **Dê consentimento explícito.** O cliente declara
   `{"elicitation": {"form": {}, "url": {}}}` nos parâmetros de cada pedido
   `_meta["io.modelcontextprotocol/clientCapabilities"]`. Os servidores **NÃO PODEM**
   enviar um modo não suportado pelo cliente
   ([capacidades](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Sem `url`, o servidor devolve o erro `-32021` com
   `data.requiredCapabilities` e não cria nenhuma ligação. Não existe alternativa de formulário,
   porque um segredo não pode utilizar o modo formulário. O SDK Python anuncia ambos os modos
   sempre que lhe é passado qualquer `elicitation_callback`, pelo que `url_client.py` cancela
   os pedidos de formulário que não apresenta.
2. **Estabeleça a correlação de forma opaca.** A ligação termina num ID aleatório de 32 caracteres. Não contém
   nome de utilizador, cidade ou chave. O servidor mantém o proprietário e a expiração na sua própria
   memória e inclui o mesmo ID em `requestState`, o que `MCPServer` o sela para que
   o cliente não o possa ler nem alterar.
3. **Peça consentimento.** O cliente mostra qual servidor está a fazer o pedido, o motivo,
   o URL completo e o anfitrião realçado, além de avisos sobre Punycode, texto
   antes de `@`, e páginas que não utilizam HTTPS. Apenas `open` abre o browser; qualquer outra
   resposta é um cancelamento. O cliente nunca obtém o URL nem os respetivos metadados.
4. **Conclua fora de banda.** A página aceita a chave apenas da mesma pessoa
   que iniciou o pedido, apenas da sua própria origem e apenas uma vez.
5. **Repita o pedido para obter o resultado.** `accept` significa «dei o meu consentimento», não «concluí».
   O cliente repete o pedido original `tools/call` com um novo ID JSON-RPC, os
   mesmos argumentos, o valor exato `requestState`e `inputResponses.connect`.
   O servidor verifica o seu próprio registo. Se a página ainda não estiver concluída, o servidor
   devolve outro `input_required` com a mesma ligação, e o cliente não
   pede novamente consentimento
   ([pedidos no modo URL](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

A revisão 2026-07-28 removeu `notifications/elicitation/complete` e o campo
`elicitationId` . O cliente obtém o resultado repetindo o pedido original
e os servidores que precisam de correlacionar repetições incluem o seu próprio identificador em
`requestState` ([item 11 do registo de alterações](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Não espere por uma notificação de conclusão.

### Executar o laboratório do modo URL

Em `solution/python`, com o ambiente de
[solução Python](solution/python/README.md) ativo:

```powershell
python -W error url_client.py
```

Escreva `open`. O navegador predefinido abre a página. Inicie sessão como `local-process`,
introduza uma chave inventada, como `demo-key-12345` (8-64 letras, dígitos, hífenes ou
sublinhados)e selecione **Ligar**. Regresse ao terminal e prima Enter.
A porta e o ID da ligação são diferentes em cada execução:

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

Se premir Enter antes de terminar, verá uma segunda
`input_required` linha e `The server says the browser step isn't finished yet.`
Execute novamente e escreva `decline` para ver um resultado claramente não bem-sucedido:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Utilize `--no-browser` para imprimir o URL em vez de abrir um navegador. Para HTTP,
execute `python -W error url_server.py --http` num terminal e
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` noutro.
O cliente envia `Bearer local-alice`, por isso inicie sessão na página como `local-alice`.
Estas sessões de demonstração são públicas; uma página real utiliza o seu próprio início de sessão, como uma sessão
OpenID Connect.

### Como o laboratório cumpre as regras de segurança

Todas as regras provêm da
[página de elicitação](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
salvo indicação em contrário.

| Regra | Força | Neste laboratório |
| --- | --- | --- |
| Mostrar qual o servidor que está a solicitar informações | Cliente **DEVE** | O pedido identifica o servidor e o respetivo transporte. |
| Oferecer opções claras para recusar e cancelar | Cliente **DEVE** | `decline` e `cancel` no pedido; `cancel` enquanto aguarda. |
| Não pré-carregar o URL nem os respetivos metadados | Cliente **NÃO DEVE** | O cliente nunca se liga à página; os testes contabilizam todos os pedidos à página. |
| Não abrir o URL sem consentimento explícito | Cliente **NÃO DEVE** | Apenas `open` abre o navegador. |
| Mostrar o URL completo antes do consentimento | Cliente **DEVE** | `Full URL:` linha, com os caracteres não ASCII escapados. |
| Destacar o domínio; alertar para Punycode | Cliente **DEVERIA** | `Destination: >>> host <<<` e avisos. |
| Abrir o URL de modo que o cliente e o modelo não possam ver o conteúdo nem os dados introduzidos | Cliente **DEVE** | O navegador do sistema abre-o; o cliente nunca lê a página. |
| Não incluir dados do utilizador final nem acesso pré-autenticado no URL | Servidor **NÃO DEVE** | A ligação contém apenas um ID aleatório; a página continua a exigir início de sessão. |
| O utilizador que conclui o passo é o utilizador que o iniciou | Servidor **DEVE** | O início de sessão na página tem de corresponder ao autor do pedido que criou a ligação. |
| Associar a elicitação ao cliente e à identidade do utilizador | Servidor **DEVE** | A ligação e o `requestState` selado são associados ao autor do pedido. |
| As credenciais não passam pelo cliente; o servidor não as envia ao cliente | **DEVE** ([secção sobre fluxos OAuth](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | O resultado da ferramenta indica apenas que a chave permaneceu no servidor. |
| Tratar a recusa e o cancelamento | Servidor **DEVE** | O servidor descarta a ligação e devolve um resultado de erro. |
| Utilizar HTTPS fora do desenvolvimento | Servidor **DEVERIA** | HTTP em loopback destina-se apenas a este laboratório. |

Estas opções são exercícios, não regras do protocolo: cada ligação funciona uma vez e
expira com o estado do pedido após dez minutos, e a página verifica `Host`
e `Origin` e envia `no-store` e uma política de segurança de conteúdos restritiva.
O modo URL liga-se a um serviço de terceiros; não serve para iniciar sessão no servidor MCP.
Os servidores **NÃO DEVEM** depender do modo URL para autorizar os próprios utilizadores.

### Verificar o modo URL

Em `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Espere `Ran 27 tests` e `OK`. Os testes respondem em nome do utilizador através de
callbacks injetados e atuam como o navegador com um cliente HTTP local, pelo que não é aberto nenhum
navegador real.

| O que é comprovado | Testes em `test_url_mode.py` salvo indicação em contrário |
| --- | --- |
| Ativação local explícita | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Destino exato e consentimento | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Sem pré-carregamento | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Correlação opaca | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| O segredo não passa pelo cliente | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Repetição para obter o resultado; sem `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Formulário ou URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| A recusa é um resultado claramente não bem-sucedido | `test_decline_discards_the_link_and_a_replay_starts_over` |
| O mesmo utilizador inicia e conclui | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Desconhecido `resultType` é inválido | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Exercício de paridade (Java)

Adapte o cliente do modo URL à API moderna do SDK Java
(`io.modelcontextprotocol.modern`). Está disponível uma resposta resolvida no
[cliente Java do modo URL](solution/java/README.md). É apenas um cliente; comunica
com o `url_server.py`.

1. Anuncie `elicitation.url` em cada pedido, nas capacidades do cliente.
2. Quando uma ferramenta devolve `input_required` com um pedido do modo URL, imprima o
   nome do servidor, o URL completo e o anfitrião; em seguida, leia `open`, `decline`, ou
   `cancel`.
3. Abra o URL apenas depois de `open`, utilizando `java.awt.Desktop.browse` ou
   imprimindo-o. Não envie nenhum pedido HTTP para esse URL a partir do cliente.
4. Repita o `tools/call` original com um novo ID de pedido, os mesmos
   argumentos e exatamente o mesmo `requestState`, e `inputResponses.connect`.
5. Rejeite qualquer `resultType` que não seja `complete` ou `input_required`.
6. Aponte-o para `url_server.py --http` e confirme que imprime as mesmas linhas de
   `complete:` e `error: decline:` que o cliente Python.

A resposta resolvida inclui 4 testes JUnit, e `parity_check.py` executa 6 cenários
que comparam linha a linha as transcrições de Java e Python. Falta ainda resolver uma questão:
O SDK Java 2.2.0 aceita um resultado sem `resultType` como `complete`, mesmo de um servidor de
2026-07-28, e um teste de paridade regista esse comportamento. A abertura de um navegador real está
**NÃO VERIFICADA**; as verificações automatizadas utilizam `--no-browser`.

## O que isto substitui

A elicitação utiliza o padrão
[MRTR atual](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Não transforma payloads obsoletos de Sampling ou Roots em APIs recomendadas.
Para a geração de modelos, utilize os
[clientes de fornecedor direto](../03-llm-client/README.md) ou
[chame diretamente um modelo (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Para obter contexto, utilize [argumentos de documentos numa lista de permissões](../17-stateless-core/README.md).
Consulte [onde a lição 3.14 transferiu](../14-sampling/README.md) e o
[registo obsoleto](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Proveniência das fontes

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  e `src/mcp/server/mcpserver/tools/base.py`;
  [guia MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  e `packages/server/src/server/requestStateCodec.ts`
  ([origem](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  e `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([origem](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- O modo URL utiliza os tipos `mcp==2.3.0` instalados `ElicitRequestURLParams` e
  `InputRequiredResult` (`mcp_types/_types.py`). A capacidade do cliente provém de
  de `ClientSession` (`mcp/client/session.py`), que declara em conjunto os modos de formulário e URL sempre que um
  está definido. `elicitation_callback` está definido.
- Especificação: [elicitação](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [pedidos de múltiplas rondas (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` regras](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  e [registo de alterações](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

As execuções registadas e as limitações estão no [relatório de migração](../../working/mcp-2026-07-28-migration.md).
Regressar ao [percurso de aprendizagem do módulo](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->