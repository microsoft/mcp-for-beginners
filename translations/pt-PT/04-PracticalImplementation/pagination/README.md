# Paginação e conjuntos de resultados extensos

Esta lição tem como alvo [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermédio. **Tempo estimado:** 45–90 minutos, sem incluir a configuração
e as transferências. Utilize CPython `3.13.17` e o `mcp` SDK oficial `2.3.0`.

Antes de começar, conclua [implementação prática](../README.md) ou esteja
à vontade para executar um cliente e um servidor Python através da entrada padrão/e da saída padrão
(`stdio`). Um cursor é um marcador fornecido pelo servidor para a página seguinte; um
cursor opaco é aquele que o cliente trata como um valor não interpretado.

Aprenda a devolver páginas limitadas, transportar um cursor opaco, preservar uma ordenação estável
e rejeitar cursores inválidos. O
[servidor](../../../../04-PracticalImplementation/pagination/server.py) e o [cliente](../../../../04-PracticalImplementation/pagination/client.py) executam-se com o SDK oficial.

## Porquê paginar?

Devolver uma base de dados ou diretório inteiro pode esgotar a memória, atrasar a primeira
resposta útil e exceder o contexto ou o limite de pedidos do cliente. Obtenha e
processe uma página limitada de cada vez.

O MCP suporta paginação por cursor em `tools/list`, `resources/list`,
`prompts/list`e `resources/templates/list`. Uma página contém entradas e,
quando existe outra página, `nextCursor`. O cliente envia esse valor exato como
`cursor` no pedido seguinte. Um valor ausente ou nulo `nextCursor` termina a travessia.

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## Execute o exemplo completo

A partir deste diretório, utilize Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

O cliente inicia o seu próprio subprocesso e imprime os nomes dos doze itens em JSON.
O conjunto de testes abrange este catálogo, um caso de teste com cursor vazio, o laboratório de colocação em cache
e o exemplo prático em Python.
Procure `"items": ["Item 001", ... "Item 012"]` e
`"supported_versions"` que contenham `2026-07-28`. O JSON exato é impresso numa
única linha. Para parar mais cedo, prima Ctrl+C.

Se o PowerShell bloquear a ativação, utilize diretamente o interpretador:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
depois `.\.venv\Scripts\python.exe client.py` e
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` após a
instalação. Se uma importação falhar, confirme que o comando de instalação foi concluído
no ambiente ativo.

**Resolução de problemas no Windows:** A descoberta pode exceder o tempo limite mesmo com
`PYTHONUNBUFFERED=1`. Se o cliente ou os testes excederem o tempo limite enquanto aguardam por
`server/discover`, verifique as versões do Python e do `mcp` , registe o erro
e não parta do princípio de que o catálogo foi percorrido.

O catálogo é público, imutável e deliberadamente pequeno: doze recursos
servidos em páginas de quatro. Não demonstra o desempenho de uma base de dados nem
a autorização. Ambos os pontos finais são processos locais de stdio, não serviços remotos.

## Compreenda a implementação

### Funções de chamada do servidor

[server.py](../../../../04-PracticalImplementation/pagination/server.py) utiliza o `on_list_resources` callback
de baixo nível do SDK porque precisa de controlar explicitamente a paginação. Um callback é uma função que o
SDK chama quando recebe um pedido. Este callback recebe parâmetros de paginação
e devolve um `ListResourcesResult`. O SDK acrescenta os detalhes do
servidor e as indicações de colocação em cache: private significa que o resultado não se destina a uma cache partilhada,
e um tempo de vida igual a zero significa que não deve ser reutilizado como resultado atual.

O servidor reconhece apenas os marcadores exatos que pode emitir para a versão do
catálogo `v1`. Nunca converte uma entrada arbitrária num deslocamento de lista sem validação.
Um cursor vazio, malformado, fora do intervalo ou desatualizado devolve `-32602`
(`Invalid Params`), em vez de reiniciar silenciosamente a primeira página. Este
servidor nunca emite `""`, pelo que, neste caso, um cursor vazio é simplesmente um que não
emitiu. Outro servidor pode emitir `""` como cursor válido; consulte
[Distinga um cursor vazio de um cursor omitido](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` só resolve URIs presentes no mesmo catálogo; um
item desconhecido também devolve `-32602`.

A representação em cadeia destes marcadores não é uma API do cliente. Os clientes
não devem analisá-los, incrementá-los nem criar os seus próprios marcadores.

### Percurso do cliente

[client.py](../../../../04-PracticalImplementation/pagination/client.py) seleciona a versão atual do protocolo e envia
`server/discover` para perguntar que funcionalidades o servidor suporta. O SDK também contém um resultado de descoberta
pré-preenchido quando é selecionada uma versão. Esse resultado local
por si só não prova que o servidor recebeu um pedido, por isso o cliente verifica e
utiliza a resposta efetiva.

Em seguida, o percurso:

1. Pede a primeira página sem cursor.
2. Processa as entradas devolvidas e lê os respetivos recursos.
3. Reenvia `next_cursor` sem alterações.
4. Só termina quando não existe um cursor seguinte. A verificação é `cursor is None`, por isso
   um cursor de cadeia vazia dá continuidade ao percurso.
5. Rejeita um cursor repetido em vez de entrar num ciclo infinito.

O auxiliar `iter_pages(client)` de [client.py](../../../../04-PracticalImplementation/pagination/client.py) implementa os passos 1,
3, 4 e 5 e produz uma página de cada vez.

Esta pequena demonstração acumula os nomes dos doze itens para facilitar a leitura do resultado.
Em conjuntos de dados grandes, processe ou produza cada página dentro do ciclo, em vez de
reter todas as entradas. Limite também o número total de páginas, o tempo decorrido e as leituras de recursos a jusante,
de acordo com o orçamento da sua aplicação.

## Distinga um cursor vazio de um cursor omitido

Um pedido sem `cursor` solicita a primeira página. Um pedido com
`cursor: ""` solicita a página indicada pelo servidor através da cadeia vazia.
São pedidos diferentes e devem ser tratados de forma diferente.

A [especificação de paginação](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
indica:

- Os clientes **TÊM** de tratar os cursores como tokens opacos.
- Uma cadeia vazia é um cursor válido e, por isso, os clientes **NÃO DEVEM** tratá-la como o
  fim dos resultados.
- Os clientes **DEVEM** tratar a ausência de `nextCursor` como o fim dos resultados.
- Os cursores inválidos **DEVEM** resultar num erro com o código `-32602`.
- Os clientes **NÃO DEVEM** presumir um tamanho de página fixo.

A [especificação de colocação em cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
acrescenta que os servidores **TÊM** de aplicar o mesmo `cacheScope` a todas as páginas de resposta
de um determinado pedido de lista.

Exercício: em Python, compare o cursor com `None`. `if not cursor` e
`if cursor:` ambos tratam `""` como «não há mais páginas», pelo que o percurso termina mais cedo
e descarta silenciosamente o resto da lista. Em TypeScript, compare com
`undefined` em vez de testar o valor lógico.

Os [testes de paginação](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) utilizam um pequeno
servidor de teste cujo primeiro `nextCursor` é `""`. Verificam cada caso
separadamente:

| Teste | Pedido | O que comprova |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Sem cursor | O servidor devolve a primeira página e o seu `nextCursor` é `""`, o que significa que há mais resultados. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | O servidor devolve a segunda página, não a primeira. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | O percurso não envia cursor, depois `""`, depois `page-3`, devolve os cinco itens e todas as páginas têm o mesmo `ttlMs` e `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Primeira página em cache, depois `cursor: ""` | O cliente SDK colocou em cache apenas a página sem cursor. O pedido com `""` continuou a chegar ao servidor. |

Para verificar os testes, altere `if cursor is None` em `iter_pages` para
`if not cursor` e execute-os. O teste de percurso falha porque só é obtida a primeira
página. Reverta a alteração depois.

## Escolha uma estratégia de cursor

| Dados | Abordagem adequada | Limitação importante |
| --- | --- | --- |
| Catálogo imutável | Marcadores exatos com versão | Rejeitar versões desatualizadas |
| Tabela em alteração | Chave estável e critério de desempate | Definir o comportamento de inserção/e eliminação |
| Relatório instantâneo, fixo num determinado momento | ID do instantâneo e última chave | Expirar os instantâneos retidos |
| Consulta privada | Estado protegido e associado ao autor do pedido | Voltar a autorizar em cada página |

Quando as linhas partilham um valor de ordenação, um critério de desempate é um valor único adicional,
como o ID de um item, que lhes atribui uma ordem consistente.

Opaco não significa encriptado nem impossível de adivinhar. Um cursor não é autenticação
nem autorização para ler um item. A codificação Base64 representa dados como texto e é facilmente
descodificada; não é encriptação. A Base64, por si só, não garante integridade nem
confidencialidade. Para dados sensíveis, associe qualquer estado do cursor ao autor do pedido verificado, à consulta, à ordem de
ordenação, à versão do conjunto de dados e à expiração. Rejeite estados adulterados ou
expirados e evite incluir segredos nos cursores.

No caso das bases de dados, aplique a ordenação, a filtragem e os limites de página na origem dos dados.
Carregar todas as linhas e depois selecionar um intervalo não resolve a pressão sobre a memória.
Não presuma que a ordem de iteração de um diretório se mantém estável entre pedidos de páginas.

## Valide o comportamento

Os [testes do protocolo](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) utilizam clientes SDK
e subprocessos reais. Verificam:

- As três páginas são limitadas, ordenadas, completas e não se sobrepõem.
- A última página não tem cursor de continuação.
- Um pedido repetido da primeira página é determinístico.
- Os cursores inválidos e desatualizados falham, em vez de devolver uma página com aspeto de sucesso.
- É possível ler os recursos listados; os recursos desconhecidos falham.
- Os tipos de resultado atuais e os campos de cache estão presentes.

Os [testes de paginação](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) verificam
os cursores omitidos e de cadeia vazia separadamente, conforme descrito em
[Distinga um cursor vazio de um cursor omitido](#tell-an-empty-cursor-from-an-omitted-one).
A partir deste diretório, execute ambos os ficheiros:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Com a [configuração do Inspector CLI](../README.md#inspector-cli-setup), execute:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

O comando de listagem do Inspector pode seguir cursores automaticamente e apresentar as doze
entradas. Utilize os testes do SDK para inspecionar as páginas individuais de quatro entradas.

## Continue a aprender

**Verifique:** Porque é que um cliente tem de reenviar `nextCursor` sem alterações? O servidor
é responsável pelo significado do marcador; criá-lo ou alterá-lo pode selecionar a
página errada ou provocar um erro de cursor inválido.

Percorreu três páginas limitadas e aprendeu que um cursor não é uma
autorização. Regresse à [implementação prática](../README.md)ou
avance para [boas práticas](../../08-BestPractices/README.md) e
[estudos de caso](../../09-CaseStudy/README.md). Para aprofundar a gestão do contexto,
consulte a lição opcional sobre [engenharia de contexto](../../05-AdvancedTopics/mcp-contextengineering/README.md) . The specifications say return translated strings only. We have weird 139

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->