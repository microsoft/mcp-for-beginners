# Paginação e grandes conjuntos de resultados

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermediário. **Tempo estimado:** 45–90 minutos, sem contar a configuração
e os downloads. Use o CPython `3.13.17` e o `mcp` SDK `2.3.0`.

Antes de começar, conclua a [implementação prática](../README.md) ou esteja
à vontade para executar um cliente e um servidor Python por entrada padrão/e saída
(`stdio`). Um cursor é um marcador fornecido pelo servidor para a próxima página; um
cursor opaco é aquele que o cliente trata como um valor não interpretado.

Aprenda a retornar páginas limitadas, transportar um cursor opaco, preservar uma ordenação estável
e rejeitar cursores inválidos. O executável
[servidor](../../../../04-PracticalImplementation/pagination/server.py) e o [cliente](../../../../04-PracticalImplementation/pagination/client.py) usam o SDK oficial.

## Por que paginar?

Retornar um banco de dados ou diretório inteiro pode esgotar a memória, atrasar a primeira
resposta útil e exceder o contexto ou o limite de solicitações de um cliente. Busque e
processe uma página limitada por vez.

O MCP oferece suporte à paginação por cursor em `tools/list`, `resources/list`,
`prompts/list`e `resources/templates/list`. Uma página contém entradas e,
quando há outra página, `nextCursor`. O cliente envia exatamente esse valor como
`cursor` na próxima solicitação. A ausência ou o valor null `nextCursor` encerra a travessia.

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

Neste diretório, use o Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

O cliente inicia seu próprio subprocesso e imprime os nomes dos doze itens em JSON.
O conjunto de testes abrange este catálogo, um exemplo de cursor vazio, o laboratório de cache
e o exemplo prático em Python.
Procure `"items": ["Item 001", ... "Item 012"]` e
`"supported_versions"` contendo `2026-07-28`. O JSON exato é impresso em
uma linha. Para interromper antes, pressione Ctrl+C.

Se o PowerShell bloquear a ativação, use diretamente o interpretador:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
em seguida `.\.venv\Scripts\python.exe client.py` e
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` depois da
instalação. Se uma importação falhar, confira se o comando de instalação foi concluído
no ambiente ativo.

**Solução de problemas no Windows:** A descoberta pode expirar mesmo com
`PYTHONUNBUFFERED=1`. Se o cliente ou os testes expirarem enquanto aguardam
`server/discover`, confira as versões do Python e do `mcp` , registre o erro
e não presuma que o catálogo foi percorrido.

O catálogo é público, imutável e propositalmente pequeno: doze recursos
servidos em páginas de quatro. Ele não demonstra o desempenho de um banco de dados nem
a autorização. Os dois endpoints são processos stdio locais, não serviços remotos.

## Entenda a implementação

### Callbacks do servidor

[server.py](../../../../04-PracticalImplementation/pagination/server.py) usa o `on_list_resources` callback
de baixo nível do SDK, pois precisa controlar a paginação explicitamente. Um callback é uma função que o
SDK chama quando chega uma solicitação. Esse callback recebe os parâmetros de
paginação e retorna um `ListResourcesResult`. O SDK acrescenta os
detalhes e as dicas de cache do servidor: private significa que o resultado não é destinado a um cache compartilhado,
e um tempo de vida igual a zero significa que ele não deve ser reutilizado como um resultado atualizado.

O servidor reconhece apenas os marcadores exatos que pode emitir para a versão do
catálogo `v1`. Ele nunca converte uma entrada arbitrária em um deslocamento de lista sem validação.
Um cursor vazio, malformado, fora do intervalo ou obsoleto retorna `-32602`
(`Invalid Params`), em vez de reiniciar silenciosamente na primeira página. Este
servidor nunca emite `""`, então, neste caso, um cursor vazio é simplesmente um cursor que ele não
emitiu. Outro servidor pode emitir `""` como um cursor legítimo; consulte
[Diferencie um cursor vazio de um cursor omitido](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` resolve apenas URIs presentes no mesmo catálogo; um
item desconhecido também retorna `-32602`.

A representação textual desses marcadores não é uma API para clientes. Os clientes
não devem analisá-los, incrementá-los nem criar seus próprios marcadores.

### Percurso do cliente

[client.py](../../../../04-PracticalImplementation/pagination/client.py) seleciona o protocolo atual e envia
`server/discover` para perguntar quais recursos o servidor oferece. O SDK também mantém um resultado de descoberta
pré-preenchido quando uma versão é selecionada. Esse resultado local
por si só não prova que o servidor recebeu uma solicitação, então o cliente verifica e
usa a resposta real.

Em seguida, a travessia:

1. Solicita a primeira página sem cursor.
2. Processa as entradas retornadas e lê seus recursos.
3. Repassa `next_cursor` sem alterações.
4. Para apenas quando não há um próximo cursor. A verificação é `cursor is None`, portanto
   um cursor de string vazia dá continuidade à travessia.
5. Rejeita um cursor repetido em vez de entrar em um loop infinito.

O auxiliar `iter_pages(client)` em [client.py](../../../../04-PracticalImplementation/pagination/client.py) implementa as etapas 1,
3, 4 e 5 e produz uma página por vez.

Esta pequena demonstração acumula os nomes dos doze itens para facilitar a leitura da saída.
Para conjuntos de dados grandes, processe ou produza cada página dentro do loop, em vez de
manter todas as entradas. Limite também o total de páginas, o tempo decorrido e as leituras de
recursos subsequentes de acordo com o orçamento da sua aplicação.

## Diferencie um cursor vazio de um cursor omitido

Uma solicitação sem `cursor` pede a primeira página. Uma solicitação com
`cursor: ""` pede a página indicada pelo servidor com a string vazia.
São solicitações diferentes, portanto trate-as de forma diferente.

A [especificação de paginação](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
estabelece:

- Os clientes **DEVEM** tratar os cursores como tokens opacos.
- Uma string vazia é um cursor válido e, portanto, **NÃO DEVE** ser tratada como o
  fim dos resultados.
- Os clientes **DEVEM** tratar um `nextCursor` ausente como o fim dos resultados.
- Cursores inválidos **DEVEM** resultar em um erro com o código `-32602`.
- Os clientes **NÃO DEVEM** presumir um tamanho fixo de página.

A [especificação de cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
acrescenta que os servidores **DEVEM** aplicar o mesmo `cacheScope` a todas as páginas de resposta
de uma determinada solicitação de lista.

Pratique: em Python, compare o cursor com `None`. `if not cursor` e
`if cursor:` ambos tratam `""` como “não há mais páginas”, então a travessia para antes do tempo
e descarta silenciosamente o restante da lista. Em TypeScript, compare com
`undefined` em vez de testar a veracidade do valor.

Os [testes de paginação](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) usam um pequeno
servidor de teste cujo primeiro `nextCursor` é `""`. Eles verificam cada caso
separadamente:

| Teste | Solicitação | O que comprova |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Sem cursor | O servidor retorna a primeira página, e seu `nextCursor` é `""`, o que significa que há mais resultados. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | O servidor retorna a segunda página, não a primeira. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | A travessia não envia cursor, depois `""`, depois `page-3`, retorna os cinco itens, e todas as páginas têm o mesmo `ttlMs` e `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Primeira página em cache, depois `cursor: ""` | O cliente SDK armazenou em cache apenas a página sem cursor. A solicitação com `""` ainda chegou ao servidor. |

Para conferir os testes por conta própria, altere `if cursor is None` em `iter_pages` para
`if not cursor` e execute-os. O teste de travessia falha porque apenas a primeira
página é buscada. Desfaça a alteração depois.

## Escolha uma estratégia de cursor

| Dados | Abordagem adequada | Limitação importante |
| --- | --- | --- |
| Catálogo imutável | Marcadores exatos com versão | Rejeitar versões obsoletas |
| Tabela variável | Chave estável mais critério de desempate | Defina o comportamento para inserções/e exclusões |
| Relatório de instantâneo, fixado em um momento específico | ID do instantâneo e última chave | Expirar instantâneos retidos |
| Consulta privada | Estado protegido e vinculado ao chamador | Reautorizar a cada página |

Quando as linhas compartilham um valor de ordenação, um critério de desempate é um valor único adicional,
como o ID de um item, que estabelece uma ordem consistente.

Opaco não significa criptografado nem impossível de adivinhar. Um cursor não é uma autenticação
nem uma permissão para ler um item. Base64 representa dados como texto e é fácil de
decodificar; não é criptografia. Base64, por si só, não oferece integridade nem
confidencialidade. Para dados sensíveis, vincule qualquer estado do cursor ao chamador
verificado, à consulta, à ordem de classificação, à versão do conjunto de dados e à expiração. Rejeite estados adulterados ou
expirados e evite incluir segredos nos cursores.

Em bancos de dados, aplique a ordenação, a filtragem e os limites de página na fonte dos dados.
Carregar todas as linhas e depois selecionar um trecho não resolve a pressão sobre a memória.
Não presuma que a ordem de iteração de um diretório seja estável entre solicitações de página.

## Valide o comportamento

Os [testes de protocolo](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) usam clientes SDK reais
e subprocessos. Eles verificam:

- As três páginas têm limites, estão ordenadas, são completas e não se sobrepõem.
- A última página não tem cursor de continuação.
- Uma solicitação repetida da primeira página é determinística.
- Cursores inválidos e obsoletos falham em vez de retornar uma página com aparência de sucesso.
- É possível ler os recursos listados; os recursos desconhecidos falham.
- Os tipos de resultado atuais e os campos de cache estão presentes.

Os [testes de paginação](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) verificam
os cursores omitidos e os de string vazia separadamente, conforme descrito em
[Diferencie um cursor vazio de um cursor omitido](#tell-an-empty-cursor-from-an-omitted-one).
Neste diretório, execute os dois arquivos:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Com a [configuração da CLI Inspector](../README.md#inspector-cli-setup), execute:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

O comando de listagem do Inspector pode percorrer os cursores automaticamente e exibir as doze
entradas. Use os testes do SDK para inspecionar as páginas individuais de quatro entradas.

## Continue aprendendo

**Verifique:** Por que um cliente deve repassar `nextCursor` sem alterações? O servidor
define o significado do marcador; criá-lo ou modificá-lo pode selecionar a
página errada ou resultar em um erro de cursor inválido.

Você percorreu três páginas limitadas e aprendeu que um cursor não é uma
concessão de autorização. Volte à [implementação prática](../README.md)ou
continue para [as práticas recomendadas](../../08-BestPractices/README.md) e
[os estudos de caso](../../09-CaseStudy/README.md). Para um contexto mais aprofundado sobre gerenciamento de contexto,
consulte a lição opcional sobre [engenharia de contexto](../../05-AdvancedTopics/mcp-contextengineering/README.md) .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->