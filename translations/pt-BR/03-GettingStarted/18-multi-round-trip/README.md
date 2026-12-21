# Entrada do usuário em várias rodadas

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Peça ao usuário que escolha um estilo de nota sem manter aberta a solicitação original da ferramenta
aberta. O servidor retorna `input_required`; o cliente obtém uma decisão e
tenta novamente com um novo ID de solicitação. A ferramenta apenas pré-visualiza o texto: ela não chama um
modelo, salva um arquivo nem executa uma ação no mundo real.

## Objetivos de aprendizagem

- Anunciar a elicitação de formulário nos recursos do cliente em cada solicitação.
- Reconhecer `input_required`, `inputRequests`, e proteger `requestState`.
- Repetir o estado sem alterações com `inputResponses` e um novo ID JSON-RPC.
- Lidar com respostas de aceitação, recusa, cancelamento, malformadas e com estado expirado.
- Vincular uma continuação ao chamador e aos argumentos sem afirmar que há prevenção contra repetição
  nem tratar a entrada do usuário como autorização.
- Rejeitar um `resultType` que seu cliente não reconhece, em vez de tratá-lo
  como concluído.
- Coletar um segredo com elicitação em modo URL: mostrar o destino exato, pedir
  consentimento, nunca fazer pré-busca e repetir a solicitação original para obter o resultado.

## Pré-requisitos

Conclua [a lição do cliente](../02-client/README.md) e
[solicitações sem estado](../17-stateless-core/README.md). Escolha uma implementação:

| Linguagem | Ambiente de execução | SDK fixado | Instruções |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solução em Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Pacotes modulares 2.4.0; adaptador do Node 2.1.2 | [Solução em TypeScript](solution/typescript/README.md) |
| C# | SDK do .NET 10.0.404, `net10.0` | `ModelContextProtocol` e integração do ASP.NET Core 2.4.1 | [Solução em# C](solution/dotnet/README.md) |

Não são necessários recursos de nuvem nem credenciais de modelo. Estas são as versões fixadas como alvo do repositório
, não as primeiras versões com suporte; consulte a
[tabela de versões mínimas com suporte](../../working/mcp-2026-07-28-migration.md#sdk-support).
O Java tem apenas um cliente em modo URL; consulte
[o exercício de paridade (Java)](#parity-exercise-java). O Rust não está implementado aqui;
sua ausência não é evidência de uma limitação de recursos do SDK.

## Execute e observe a troca

Siga o README da sua linguagem. Por padrão, o cliente inicia um servidor STDIO real.
Para HTTP, inicie o servidor com `--http`e passe
`--url http://127.0.0.1:8018/mcp` ao cliente.

| Etapa | Comportamento real |
| --- | --- |
| Antes da entrada | O cliente chama `preview_note` com `topic: "MCP"` e metadados de recursos de elicitação de formulário. |
| Entrada necessária | O servidor conclui essa solicitação com `resultType: "input_required"`, uma `style` solicitação de entrada cujo método é `elicitation/create`, e estado de continuação protegido. |
| Decisão do usuário | O cliente solicita `brief`, `detailed`, `decline`, ou `cancel`. Uma entrada não reconhecida não é aprovação. Nenhuma solicitação do servidor para o cliente é enviada. |
| Nova tentativa | O cliente chama a mesma ferramenta com os mesmos argumentos, um novo ID JSON-RPC, o `requestState`exato, e `inputResponses.style`. Todos os metadados necessários são enviados novamente. |
| Conclusão | O servidor valida o estado e a resposta e, em seguida, retorna `resultType: "complete"`. Aceitar `brief` produz `brief note about MCP`; recusar/ou cancelar produz um resultado de erro sem nota. |

Python e TypeScript mostram explicitamente as duas chamadas. C# usa o
manipulador de elicitação e a nova tentativa automática do SDK; os testes de rede verificam o novo ID,
o estado inalterado, os argumentos e a resposta de entrada, em vez de presumir que estejam corretos.

Solicitar entrada sem esse recurso retorna `-32021`. Python e C#
verificam isso explicitamente em cada chamada de ferramenta. O auxiliar de elicitação do TypeScript verifica
ao retornar uma solicitação de entrada, inclusive ao pedir novamente após uma resposta ausente.
Ele não exige elicitação para retornar uma prévia já concluída. Os três
clientes SDK continuam anunciando o recurso de formulário em suas novas tentativas.

### Verifique `resultType` antes de agir

O [protocolo básico](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
estabelece três regras para os resultados:

- Um resultado **DEVE** incluir `resultType`. Um servidor na revisão 2026-07-28
  que omita esse campo enviou um resultado inválido.
- Um `resultType` valor que o cliente não reconhece **DEVE** ser considerado
  inválido. O conjunto compatível inclui os valores principais, `complete` e
  `input_required`, além dos valores de extensões anunciadas por meio dos
  recursos. Este cliente não anuncia nenhum.
- Os clientes **DEVEM** tratar a ausência de `resultType` como `complete` válida apenas para
  compatibilidade retroativa com servidores em revisões anteriores do protocolo, que
  não enviam o campo.

O SDK Python rejeita um resultado de ferramenta sem `resultType` em uma conexão 2026-07-28
, mas aceita uma string desconhecida, como `"mystery"`. Os clientes Python
preenchem essa lacuna com uma pequena `known()` verificação que gera um erro
em vez de exibir um resultado. `test_result_type.py` comprova ambos os casos contra
o servidor real.

## Proteja o estado de continuação

> [!WARNING]
> O modo HTTP usa identidades públicas para fins didáticos `Bearer local-alice` e
> `Bearer local-bob`. Elas não são autenticação para produção: outro usuário local
> pode se passar por qualquer uma delas. Os listeners são vinculados ao loopback, restringem o Host
> e rejeitam cabeçalhos Origin do navegador. Não os exponha nem crie túneis para eles.

O servidor deriva a identidade nesse limite local, nunca de `clientInfo`
nem de um argumento da ferramenta. O STDIO usa o limite do processo, e `local-process`.
implantações de produção precisam de credenciais validadas de forma independente e autorização
por chamada.

| Implementação | Proteção do estado |
| --- | --- |
| Python | `RequestStateSecurity` com uma chave aleatória local ao processo, expiração, vinculação à solicitação do SDK e um callback de vinculação ao chamador. |
| TypeScript | `createRequestStateCodec` com uma chave aleatória e expiração; vinculação do método assinado/ao chamador, além de valores protegidos do tópico/da ferramenta, verificados na nova tentativa. O token é assinado, **não criptografado**. |
| C# | proteção de dados efêmera e com prazo limitado do ASP.NET Core; chamador, método, ferramenta e tópico protegidos são verificados na nova tentativa. Nenhuma chave é gravada no perfil do usuário. |

O estado expira após dez minutos. Os testes definem `SAMPLE_STATE_TTL_SECONDS=1` como
para testar a expiração sem uma espera longa. Todas as implementações perdem suas chaves ao
reiniciar. Uma implantação real com várias instâncias precisa de chaves compartilhadas com segurança e de um limite
de identidade consistente.

Mantenha os tokens opacos para os clientes e não inclua segredos neles. Integridade e
expiração não tornam um token de uso único. O teste repete deliberadamente uma continuação válida
e recebe a mesma prévia inofensiva. Uma ferramenta que modifica dados precisaria de
idempotência durável vinculada ao chamador ou do consumo transacional de um nonce.
A validação da entrada e o consentimento do usuário não substituem a autorização.

## Verifique o comportamento

Cada linguagem executa os mesmos cinco testes no servidor do SDK real. Eles abrangem
os dois transportes, clientes SDK reais, recursos declarados, aceitação/recusa/
cancelamento, estilos inválidos, respostas ausentes, adulteração, alterações do chamador/ou do tópico,
expiração e repetição segura. Um registrador HTTP de encaminhamento verifica o novo ID da tentativa do cliente SDK e a repetição exata do estado. Os testes fornecem respostas determinísticas apenas
ao cliente iniciado para o teste; o cliente normal aguarda a escolha do usuário.
ao cliente iniciado para o teste; o cliente normal aguarda a escolha do usuário.

Use o Inspector 2.18.0 no modo moderno para descobrir cada servidor e listar `preview_note`.
A verificação registrada com o Inspector 2.17.0 cobriu **a descoberta de ferramentas,**, não a conclusão interativa de MRTR;
use o cliente SDK ou os testes para a troca completa de entrada.

Os testes HTTP só começam depois que o servidor responde a uma solicitação `server/discover`
real. O auxiliar `readiness.py` compartilhado tenta novamente com recuo exponencial por até 20
segundos e então falha com o último erro, para que uma máquina lenta não cause uma
falha falsa. Os servidores também começam a escutar antes de imprimir o URL.

## Solicite informações no navegador sem expor credenciais

Um formulário é como responder em voz alta a uma pergunta feita por uma recepcionista: ela
ouve sua resposta e a transmite. O modo URL é como a recepcionista indicar
uma cabine privada que pertence ao banco. Você digita seu PIN na
cabine, e a recepcionista nunca o ouve. Quando você volta, a
recepcionista pergunta novamente ao banco, e o banco informa se você concluiu.

Neste laboratório, a recepcionista é o cliente MCP, a cabine é uma pequena página que o
servidor hospeda em `127.0.0.1`, e perguntar novamente é repetir a chamada original da ferramenta
. A `demo_forecast` ferramenta precisa de uma chave de API fictícia antes de retornar uma
previsão fictícia. A chave nunca chega ao cliente, aos logs dele nem a um modelo.
Esta parte está implementada somente em Python.

### Escolha o modo de formulário ou o modo URL

| | Modo de formulário (`preview_note`) | Modo URL (`demo_forecast`) |
| --- | --- | --- |
| O servidor envia | `mode: "form"`, `message`, e `requestedSchema` | `mode: "url"`, `message`, e `url`; sem campos |
| A pessoa responde | Na própria interface do cliente | Na página do servidor, em um navegador |
| O cliente retorna | `accept` com `content`, `decline`, ou `cancel` | `accept` (somente o consentimento), `decline`, ou `cancel`; sem conteúdo |
| Quem vê a resposta | Cliente e, em seguida, servidor | Somente o servidor |
| Use para | Escolhas não confidenciais, como um estilo de nota | Senhas, chaves de API, tokens de acesso e credenciais de pagamento |
| Adesão do cliente | `elicitation.form` (um objeto vazio `elicitation` também significa formulário) | `elicitation.url` |

> [!IMPORTANT]
> Os servidores **NÃO DEVEM** usar o modo de formulário para solicitar senhas, chaves de API, tokens de acesso
> ou credenciais de pagamento, e **DEVEM** usar o modo URL para eles
> ([Elicitação: modelo de interação com o usuário](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Nunca adicione um campo de senha a um formulário, nem mesmo para uma demonstração.

### Acompanhe a troca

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

1. **Habilitar.** O cliente declara
   `{"elicitation": {"form": {}, "url": {}}}` nas capacidades de cada solicitação
   `_meta["io.modelcontextprotocol/clientCapabilities"]`. Os servidores **NÃO DEVEM**
   enviar um modo que o cliente não ofereça suporte
   ([capacidades](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Sem `url`, o servidor retorna o erro `-32021` com
   `data.requiredCapabilities` e não cria nenhum link. Não há alternativa de formulário,
   pois um segredo não pode usar o modo de formulário. O SDK Python anuncia ambos os modos
   sempre que você passa qualquer `elicitation_callback`, então `url_client.py` cancela
   as solicitações de formulário que não renderiza.
2. **Correlacione de forma opaca.** O link termina em um ID aleatório de 32 caracteres. Ele não contém
   nome de usuário, cidade ou chave. O servidor mantém o proprietário e a expiração na própria
   memória e coloca o mesmo ID em `requestState`, que `MCPServer` protege para que
   o cliente não possa ler nem alterar.
3. **Peça consentimento.** O cliente mostra qual servidor está solicitando, o motivo,
   o URL completo e o host destacado, além de avisos para Punycode, texto
   antes de `@`, e páginas que não usam HTTPS. Somente `open` abre o navegador; qualquer outra
   resposta é um cancelamento. O cliente nunca busca o URL nem seus metadados.
4. **Conclua fora de banda.** A página aceita a chave somente da mesma pessoa
   que iniciou a solicitação, somente da própria origem e somente uma vez.
5. **Tente novamente para obter o resultado.** `accept` significa “consenti”, não “concluí”.
   O cliente repete a solicitação original `tools/call` com um novo ID JSON-RPC, os
   mesmos argumentos, o `requestState`exato, e `inputResponses.connect`.
   O servidor verifica o próprio armazenamento. Se a página não estiver concluída, o servidor
   retorna outra `input_required` com o mesmo link, e o cliente não
   pede consentimento novamente
   ([solicitações em modo URL](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

A revisão 2026-07-28 removeu `notifications/elicitation/complete` e o campo
`elicitationId` . O cliente descobre o resultado repetindo a solicitação original
, e os servidores que precisam correlacionar novas tentativas colocam seu próprio identificador em
`requestState` ([item 11 do changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Não espere uma notificação de conclusão.

### Executar o laboratório do modo URL

No `solution/python`, com o ambiente da
[solução Python](solution/python/README.md) ativo:

```powershell
python -W error url_client.py
```

Digite `open`. Seu navegador padrão abrirá a página. Entre como `local-process`,
informe uma chave fictícia, como `demo-key-12345` (8 a 64 letras, dígitos, hífens ou
sublinhados)e selecione **Conectar**. Volte ao terminal e pressione Enter.
A porta e o ID do link mudam a cada execução:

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

Se você pressionar Enter antes de terminar, verá uma segunda
`input_required` linha e `The server says the browser step isn't finished yet.`
Execute novamente e digite `decline` para ver um resultado claramente malsucedido:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Use `--no-browser` para exibir a URL em vez de abrir um navegador. Para HTTP,
execute `python -W error url_server.py --http` em um terminal e
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` em outro.
O cliente envia `Bearer local-alice`, então entre na página como `local-alice`.
Esses acessos para fins didáticos são públicos; uma página real usa seu próprio método de autenticação, como uma sessão
do OpenID Connect.

### Como o laboratório atende às regras de segurança

Todas as regras vêm da
[página de elicitação](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
salvo indicação em contrário.

| Regra | Força | Neste laboratório |
| --- | --- | --- |
| Mostrar qual servidor está solicitando informações | Cliente **DEVE** | A solicitação identifica o servidor e o transporte. |
| Oferecer opções claras para recusar e cancelar | Cliente **DEVE** | `decline` e `cancel` na solicitação; `cancel` enquanto aguarda. |
| Não buscar previamente a URL nem seus metadados | Cliente **NÃO DEVE** | O cliente nunca se conecta à página; os testes contabilizam cada solicitação à página. |
| Não abrir a URL sem consentimento explícito | Cliente **NÃO DEVE** | Somente `open` abre o navegador. |
| Mostrar a URL completa antes do consentimento | Cliente **DEVE** | `Full URL:` linha, com os caracteres não ASCII escapados. |
| Destacar o domínio; avisar sobre Punycode | Cliente **DEVERIA** | `Destination: >>> host <<<` e avisos. |
| Abrir a URL para que o cliente e o modelo não possam ver o conteúdo nem a entrada | Cliente **DEVE** | O navegador do sistema a abre; o cliente nunca lê a página. |
| Nenhum dado do usuário final ou acesso pré-autenticado na URL | Servidor **NÃO DEVE** | O link contém apenas um ID aleatório; a página ainda exige autenticação. |
| O usuário que conclui a etapa é o mesmo que a iniciou | Servidor **DEVE** | A autenticação da página deve corresponder ao solicitante que criou o link. |
| Vincular a elicitação ao cliente e à identidade do usuário | Servidor **DEVE** | O link e o `requestState` selado são vinculados ao solicitante. |
| As credenciais não passam pelo cliente; o servidor não as envia ao cliente | **DEVE** ([seção sobre fluxos OAuth](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | O resultado da ferramenta informa apenas que a chave permaneceu no servidor. |
| Tratar recusa e cancelamento | Servidor **DEVE** | O servidor descarta o link e retorna um resultado de erro. |
| Usar HTTPS fora do desenvolvimento | Servidor **DEVERIA** | HTTP de loopback é apenas para este laboratório. |

Essas escolhas são práticas, não regras do protocolo: cada link funciona uma vez e
expira junto com o estado da solicitação após dez minutos, e a página verifica `Host`
e `Origin` e envia `no-store` e uma Política de Segurança de Conteúdo restritiva.
O modo URL se conecta a um serviço de terceiros; não é uma autenticação no servidor MCP.
Os servidores **NÃO DEVEM** depender do modo URL para autorizar usuários neles mesmos.

### Verificar o modo URL

Em `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Espere `Ran 27 tests` e `OK`. Os testes respondem em nome da pessoa por meio de callbacks injetados
e atuam como o navegador com um cliente HTTP local, portanto nenhum navegador real
é aberto.

| O que foi comprovado | Testes em `test_url_mode.py` salvo indicação em contrário |
| --- | --- |
| Consentimento explícito local | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Destino exato e consentimento | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Sem busca prévia | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Correlação opaca | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| O segredo não passa pelo cliente | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Nova tentativa para o resultado; sem `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Formulário versus URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| A recusa resulta claramente em insucesso | `test_decline_discards_the_link_and_a_replay_starts_over` |
| O mesmo usuário inicia e conclui | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Desconhecido `resultType` é inválido | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Exercício de paridade (Java)

Adapte o cliente do modo URL para a API moderna do SDK Java
(`io.modelcontextprotocol.modern`). Uma solução comentada está no
[cliente Java do modo URL](solution/java/README.md). É apenas um cliente; ele se comunica
com o servidor Python `url_server.py`.

1. Anuncie `elicitation.url` nas capacidades do cliente em cada solicitação.
2. Quando uma ferramenta retorna `input_required` com uma solicitação de modo URL, exiba o
   nome do servidor, a URL completa e o host; em seguida, leia `open`, `decline`, ou
   `cancel`.
3. Abra a URL somente depois de `open`, com `java.awt.Desktop.browse` ou então
   exiba-a. Não envie nenhuma solicitação HTTP para ela pelo cliente.
4. Repita a solicitação original `tools/call` com um ID de solicitação novo, os mesmos
   argumentos, o `requestState`exato e `inputResponses.connect`.
5. Rejeite qualquer `resultType` diferente de `complete` ou `input_required`.
6. Aponte para `url_server.py --http` e verifique se exibe as mesmas linhas de
   `complete:` e `error: decline:` que o cliente Python.

A solução comentada tem 4 testes JUnit, e `parity_check.py` executa 6 cenários
que comparam linha por linha as transcrições do Java e do Python. Resta uma lacuna:
O Java SDK 2.2.0 aceita um resultado sem `resultType` como `complete`, até mesmo de um servidor de
2026-07-28, e um teste de paridade registra isso. A abertura de um navegador real está
**NÃO VERIFICADA**; as verificações automatizadas usam `--no-browser`.

## O que isso substitui

A elicitação usa o padrão atual
[MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Ela não transforma payloads obsoletos de Sampling ou Roots em APIs recomendadas.
Para geração de modelos, use os clientes existentes de
[provedores diretos](../03-llm-client/README.md) ou
[chame um modelo diretamente (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Para contexto, use [argumentos de documentos permitidos](../17-stateless-core/README.md).
Consulte [para ver onde a lição 3.14 transferiu](../14-sampling/README.md) e o
[registro obsoleto](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Procedência das fontes

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  e `src/mcp/server/mcpserver/tools/base.py`;
  [guia do MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  e `packages/server/src/server/requestStateCodec.ts`
  ([fonte](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  e `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([fonte](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- O modo URL usa os `mcp==2.3.0` tipos `ElicitRequestURLParams` instalados e
  `InputRequiredResult` (`mcp_types/_types.py`). A capacidade do cliente vem
  de `ClientSession` (`mcp/client/session.py`), que declara os modos de formulário e URL
  em conjunto sempre que um `elicitation_callback` está definido.
- Especificação: [elicitação](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [solicitações de várias interações (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` regras](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  e [registro de alterações](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

As execuções registradas e as limitações estão no [relatório de migração](../../working/mcp-2026-07-28-migration.md).
Voltar ao [percurso de aprendizagem do módulo](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->