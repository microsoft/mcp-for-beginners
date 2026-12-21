# Boas práticas de desenvolvimento com MCP

[![Vídeo da lição sobre boas práticas de desenvolvimento com MCP](../../../translated_images/pt-PT/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

O vídeo é complementar. Consulte as orientações versionadas e os exemplos executáveis
abaixo para conhecer o protocolo atual.

## Visão geral

Crie ferramentas fiáveis do Model Context Protocol (MCP) verificando três aspetos:
as mensagens entre o cliente e o servidor, o comportamento da sua aplicação e os
serviços externos a que esta acede. Um teste unitário bem-sucedido, por si só, não prova que um
cliente e um servidor conseguem comunicar nem que uma implementação está pronta para produção.

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Inclui um servidor e um cliente MCP locais em Python, bem como um exercício
opcional de fiabilidade. Os exemplos usam dados fictícios e não requerem uma conta na nuvem
nem uma chave de API de modelo.

**Nível:** Intermédio. **Duração:** 20–40 minutos, sem contar a configuração e as transferências.

## Antes de começar

Conclua [Implementação prática](../04-PracticalImplementation/README.md)
ou um exercício equivalente sobre o primeiro servidor e cliente MCP. Deve estar familiarizado
com funções Python, objetos JSON, ferramentas de linha de comandos e os termos do MCP
*cliente*, *servidor*, e *ferramenta*. Não precisa de experiência com implementações em produção.

Comece pela pesquisa de documentos abaixo e, em seguida, use os respetivos testes para relacionar cada
prática com um resultado observável. Depois da verificação dos conhecimentos, escolha a
lição opcional sobre fiabilidade ou avance para os estudos de caso.

## Objetivos de aprendizagem

No final desta lição, será capaz de:

- Conceber ferramentas focadas, com entradas limitadas e saídas estruturadas.
- Distinguir erros de protocolo de falhas na execução de ferramentas.
- Combinar ferramentas sem ocultar falhas nem repetir escritas de resultado incerto.
- Testar separadamente o comportamento da aplicação, a comunicação entre cliente e servidor e as mensagens
  em bruto.
- Planear controlos de acesso, monitorização, colocação em cache e testes de desempenho sem
  confundir um exercício com uma implementação em produção.

## Princípios fundamentais do MCP

O MCP usa JSON-RPC 2.0 (os pedidos identificam um método e têm um ID para associar
à resposta), e não uma coleção normalizada de rotas REST, como
`GET /tools` ou `POST /mcp/execute`. Com Streamable HTTP, envie métodos JSON-RPC
para o ponto final POST MCP do servidor. Com stdio, troque mensagens delimitadas por novas linhas
com o processo do servidor através dos respetivos fluxos de entrada e saída padrão.

Um SDK (kit de desenvolvimento de software) fornece código para implementar um cliente ou
servidor. Um esquema descreve a estrutura e os limites da entrada ou da saída.
A autorização determina se um interlocutor identificado pode executar uma ação.
Uma operação é *idempotente* quando a sua repetição não repete o efeito.

### Comece pela descoberta e por uma chamada de ferramenta

O exemplo local apresentado mais adiante nesta lição segue estes passos:

1. O cliente pergunta ao servidor que versões do protocolo e capacidades
   este oferece. Este passo chama-se *descoberta* e usa `server/discover`.
2. O cliente verifica se o servidor oferece `2026-07-28` e chama
   `search_documents`. Os testes também verificam as ferramentas disponíveis.
3. O servidor devolve um resultado; o cliente verifica se existe um erro da ferramenta e
   valida o resultado antes de o usar.

Cada pedido inclui a versão do protocolo, a identidade do cliente e as respetivas
capacidades num objeto de metadados denominado `_meta`. Estes metadados não são prova de
identidade: as operações protegidas continuam a exigir autenticação e autorização.
Nesta revisão, os pedidos não dependem de um handshake MCP nem de uma sessão de protocolo.

Com Streamable HTTP, envie os cabeçalhos `MCP-Protocol-Version` e `Mcp-Method` .
Envie também `Mcp-Name` para `tools/call`, `resources/read`e `prompts/get`.
Cada valor de cabeçalho tem de corresponder ao campo correspondente no corpo do pedido.
O exercício local usa stdio, pelo que não testa estes cabeçalhos HTTP.

### Funcionalidades a verificar quando forem necessárias

O exemplo usa um pequeno subconjunto do MCP. Quando a sua aplicação acrescentar outras
funcionalidades, teste-as separadamente:

| Se a sua aplicação precisar de… | Verifique este comportamento |
| --- | --- |
| Resultados ou respostas reutilizáveis | `resultType` é `"complete"` ou `"input_required"`, ou `"task"` quando a extensão Tasks tiver sido negociada. Rejeite um valor que não reconheça. A descoberta, as listas e as leituras de recursos incluem indicações de cache: `ttlMs` descreve durante quanto tempo uma resposta pode ser reutilizada e `cacheScope` descreve onde pode ser reutilizada. |
| Notificações de alterações | Ative com `subscriptions/listen`. Uma notificação de alteração é independente das atualizações de progresso de um pedido individual. |
| Mais do que uma troca para concluir um pedido | Um pedido com várias viagens de ida e volta (MRTR) prossegue com o mesmo `requestState` e um novo ID JSON-RPC. Antes de confiar nesse estado, o servidor verifica a sua integridade, o interlocutor, o pedido de origem e a validade. |
| Trabalho de longa duração | Use a extensão Tasks opcional em vez da API Tasks experimental de `2025-11-25`. Um ID de tarefa não impede escritas duplicadas. |

Use um SDK que implemente a revisão selecionada e, em seguida, teste as mensagens enviadas
através do transporte real. Uma importação bem-sucedida ou uma definição de versão, por si só,
não estabelece compatibilidade. O suporte a clientes mais antigos é uma decisão separada
que exige testes próprios. As [regras de versionamento][versioning],
[especificação do transporte][http]e o [registo de alterações][changelog] fornecem os detalhes.

## Boas práticas oficiais do MCP

### Controlo do utilizador e autorização

A [especificação de ferramentas][tools] recomenda a participação de uma pessoa no processo, a visibilidade da
atividade das ferramentas e pedidos de confirmação, sobretudo para operações sensíveis. Não
exige **nem** impõe uma interface de utilizador específica ou uma nova caixa de diálogo de confirmação
antes de cada chamada de ferramenta. Escolha uma política de aprovação da aplicação que
tenha em conta o risco da operação; nunca use a aprovação como substituto da autorização do
servidor.

Valide a identidade e as permissões em cada pedido protegido. Determine o
principal a partir de um contexto de transporte ou servidor fidedigno, não de um valor fornecido pelo modelo, como
`caller_id`uma função ou um inquilino. Um ID de documento devolvido ou um identificador de fluxo de trabalho identifica
um estado; não concede acesso ao mesmo.

Para implementações HTTP remotas, siga a [especificação de autorização][auth]
e os requisitos de transporte, incluindo a validação de Origin, autenticação
adequada, limites de taxa e tamanhos de pedido limitados. Restrinja as credenciais
ao emissor e ao público-alvo pretendidos. Não encaminhe um token de um serviço a montante
como credencial de uso geral.

### Limites de entrada, saída e funcionalidades

Descreva as entradas com JSON Schema e aplique as mesmas restrições durante a execução.
Use operações específicas, como `search_documents(category, limit)` em vez de
uma ferramenta de execução SQL de uso geral. Vincule os valores da base de dados através de marcadores de posição;
não crie instruções SQL concatenando argumentos nem dependa da filtragem por palavras-chave.

Devolva apenas os campos de que o interlocutor necessita. Quando uma ferramenta declara uma `outputSchema`,
a sua `structuredContent` tem de estar em conformidade. Trate as descrições e anotações das ferramentas,
o texto dos recursos e o conteúdo a jusante como dados, não como instruções ou autoridade.

Não acrescente novas dependências de Roots, Sampling, Logging ou Dynamic
Client Registration, que estão obsoletos. O [registo de funcionalidades obsoletas][deprecated] explica
as vias de migração e o período de compatibilidade.

## Exemplos de implementação prática

### Execute a pesquisa de documentos

Requisitos: **Python 3.13**, incluindo `sqlite3`, e acesso à Internet para
instalar as dependências fixadas. A partir da raiz do repositório, crie um ambiente
virtual e ative-o:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

No macOS ou Linux, use `python3 -m venv .venv` e
`source .venv/bin/activate` em alternativa. Em seguida, execute o seguinte a partir da raiz do
repositório. A variável de ambiente desativa o armazenamento em buffer dos fluxos padrão do Python para
o cliente e o respetivo subprocesso do servidor:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

No macOS ou Linux, defina `export PYTHONUNBUFFERED=1` em alternativa e use barras
normais nos caminhos.

O cliente inicia e termina o seu próprio servidor stdio. O JSON na saída padrão contém dois guias e uma
referência:

```json
{
  "guide": {
    "matches": [
      {"document_id": 1, "title": "Build your first tool"},
      {"document_id": 2, "title": "Test your tool"}
    ],
    "returned_count": 2
  },
  "reference": {
    "matches": [
      {"document_id": 3, "title": "Reader's reference"}
    ],
    "returned_count": 1
  }
}
```

O comando de teste termina com `Ran 7 tests` e `OK`. Para inspecionar um limite,
abra `test_practices.py` e procure
`test_workflow_does_not_report_partial_success`: uma pesquisa obrigatória que falhe tem de
fazer falhar o fluxo de trabalho, em vez de devolver uma lista de leitura incompleta.

Se `python` não for encontrado, instale o Python 3.13 e volte a abrir o terminal. Se
`No module named 'mcp'` for apresentado, ative o mesmo ambiente virtual utilizado
na instalação e volte a executar o `pip install` comando. Se `server/discover`
exceder o tempo limite, confirme que `PYTHONUNBUFFERED` está definido no terminal onde está a executar o
cliente. No Windows, esta definição pode não impedir os tempos limite. Se o tempo limite
persistir, volte a executar o comando e examine o erro. Pode continuar com o
[guia complementar de fiabilidade](./reliability-sidecars/README.md)
enquanto investiga. Se um teste falhar, confirme que é executado a partir da raiz do repositório
com as dependências fixadas; não considere um resultado parcial como um êxito.

Abra os ficheiros-fonte completos em vez de tentar reconstruir um SDK a partir de fragmentos:

- [Operação do servidor e da base de dados](../../../08-BestPractices/samples/python/server.py)
- [Cliente SDK e fluxo de trabalho limitado](../../../08-BestPractices/samples/python/client.py)
- [Testes da aplicação, do SDK e do protocolo](../../../08-BestPractices/samples/python/test_practices.py)
- [Dependência fixada](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> Este é um exercício stdio local, com uma identidade de demonstração fixa e uma
> base de dados temporária. Não é um serviço remoto, autenticado e multiutilizador.
> O filtro por proprietário demonstra onde a identidade fidedigna restringe uma consulta;
> não implementa autenticação nem um limitador de taxa para produção.

### Mantenha a ferramenta focada

`search_documents` aceita uma categoria e um limite. As anotações de tipo de Python
e as restrições do Pydantic geram o esquema de entrada do SDK: a categoria é uma
enumeração e o limite é um número inteiro estrito entre 1 e 20. O modelo não pode selecionar
um caminho da base de dados nem um interlocutor através dos argumentos declarados pela ferramenta.

O processador delega em `query_documents`, que valida de forma independente as suas
entradas da aplicação. Assim, é possível testar chamadas diretas sem executar um servidor
MCP. Abre a base de dados configurada em modo só de leitura e seleciona colunas
explícitas, por uma ordem determinística e com um limite vinculado:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

Este é um excerto de `query_documents`, não um programa autónomo.
Consulte as [orientações sobre a vinculação de parâmetros do SQLite][sqlite] para obter informações sobre a API subjacente.
Num serviço implementado, obtenha `caller_id` a partir do contexto do pedido verificado e
use uma conta da base de dados com as permissões mínimas necessárias.

### Defina contratos explícitos para resultados e erros

`SearchResult` define `matches` e `returned_count`. O SDK gera o respetivo
esquema de saída e emite conteúdo estruturado, bem como um bloco de conteúdo textual
JSON. `returned_count` é o comprimento desta página limitada, não uma estimativa de
todas as correspondências.

Um resultado vazio corresponde a uma consulta bem-sucedida sem registos correspondentes. Uma falha da base de dados
não é um resultado vazio: o processador regista uma exceção em `stderr`
e lança a `ToolError` do SDK com uma mensagem controlada e útil. Não
devolve ao cliente caminhos da base de dados nem o texto da exceção.

O contrato de erros das [ferramentas][tools] distingue erros de protocolo (um pedido
não pode ser processado como uma mensagem MCP) de erros de ferramenta (a operação
pedida falhou):

| Falha | Tratamento esperado |
| --- | --- |
| JSON-RPC malformado ou método desconhecido | Erro de protocolo; examine o respetivo código. |
| Versão do protocolo não suportada | Escolha uma versão mutuamente suportada ou pare. |
| Falha de validação ou execução da ferramenta | Um resultado da ferramenta com `isError: true`. |
| Recurso desconhecido | Parâmetros inválidos (`-32602`), não o anterior `-32002`. |
| Desligação após o envio de uma escrita | Resultado desconhecido; reconcilie primeiro. |

Uma versão não suportada produz `UnsupportedProtocolVersionError` (`-32022`).
Nunca trate um resultado de erro da ferramenta como saída empresarial bem-sucedida.

O cliente verifica `is_error` e valida `structured_content` de acordo com
`SearchResult` antes de o utilizar. Não conclua que a ferramenta foi bem-sucedida apenas com base num HTTP 200.

## Boas práticas de teste

### Testes da aplicação

Os testes de exemplo `QueryTests` verificam resultados limitados pelo proprietário, ordem determinística,
limites, uma página vazia válida, entradas inválidas, valores entre aspas e o comportamento perante uma base de dados inexistente.
Os acessórios temporários isolam os testes e são removidos após cada execução.
Não precisam de uma conta na nuvem nem de um LLM.

Substitua um serviço externo por um objeto de teste apenas quando precisar de o isolar.
Por exemplo, um cliente MCP simulado pode testar o tratamento de erros do fluxo de trabalho, mas
não consegue provar que as mensagens reais, a descoberta, os esquemas ou o transporte funcionam.

### Testes do SDK e do protocolo

`ProtocolTests` iniciam o processo real do servidor e utilizam o cliente MCP
instalado. Enviam `server/discover`, verificam a revisão oferecida e utilizam a
resposta antes de listar e chamar ferramentas. Isto é importante porque o SDK testado
pode preencher a respetiva cache de descoberta com `Client(..., mode="2026-07-28")` sem
consultar o servidor. Uma definição de versão, por si só, não comprova que o servidor a suporta.

O teste do SDK verifica o esquema da ferramenta, os resultados estruturados e em texto JSON e
as chamadas inválidas. Um teste stdio em bruto separado inspeciona as próprias mensagens,
incluindo os metadados do pedido, `resultType`, as indicações de cache, a identidade do servidor e
o erro de versão não suportada. Isto pode revelar diferenças ocultadas pelo SDK.

O teste do subprocesso executa o comando do cliente documentado e analisa o respetivo resultado.
O teste de falha do fluxo de trabalho verifica que uma pesquisa obrigatória que falha não se transforma numa
lista de leitura parcialmente bem-sucedida.

Estes são testes de regressão específicos, **não uma suite completa de conformidade com o MCP**.
Não testam cabeçalhos HTTP, verificações de Origin, OAuth, subscrições, MRTR,
Tasks ou carga de produção. Acrescente testes para as funcionalidades e a implementação que utiliza
antes de afirmar que são suportadas.

### Automatização de testes

Execute os `unittest` comandos documentados na CI com a dependência fixada
instalada. Faça com que os códigos de saída diferentes de zero falhem a tarefa e conserve como evidência a versão do runtime,
as versões das dependências, os comandos e os resultados.

Mantenha separados três tipos de evidências:

1. Os testes da aplicação estabelecem o comportamento de negócio e o tratamento de falhas.
2. Os testes do protocolo estabelecem o transporte e o comportamento das funcionalidades testados.
3. Os testes da implementação estabelecem o comportamento com o seu proxy, fornecedor de identidade,
   base de dados, limites de recursos e configuração de observabilidade.

Um teste ponta a ponta orientado por modelo acrescenta evidências sobre a seleção de ferramentas, a
experiência de aprovação e a apresentação dos resultados. Não substitui testes
de protocolo repetíveis.
Utilize dados de teste fictícios e identidades de teste com privilégios mínimos, em vez de um
token bearer codificado diretamente no código.

## Padrões de conceção de fluxos de trabalho MCP

### Encadeamento e composição

Utilize o [cliente `reading_list`](../../../08-BestPractices/samples/python/client.py) como um pequeno exemplo de
composição. Efetua duas pesquisas independentes, valida ambos os
resultados e, em seguida, cria um resultado organizado por categoria. O fluxo de trabalho tem um
prazo limite de 10 segundos e cria exatamente duas tarefas subordinadas.

Por exemplo, repetir a criação idempotente de um pedido não deve criar um segundo
pedido. Uma pesquisa só de leitura é mais simples, mas continua a precisar de um prazo limite e de tratamento de
erros.

Numa cadeia de processamento de documentos, torne explícita cada transição:

| Etapa | Contrato a validar antes da etapa seguinte |
| --- | --- |
| Obter | ID de documento autorizado, número de bytes limitado e tipo de suporte suportado. |
| Extrair | Texto e estado da extração; não gerar um resumo se a extração tiver falhado. |
| Classificar | Um valor pertencente a um conjunto de categorias documentado, com proveniência. |
| Resumir | Um resumo associado ao ID de origem e à versão do conteúdo. |

Transmita apenas os campos necessários, não o resultado completo de uma ferramenta anterior. Persista o
estado entre chamadas através de um identificador explícito, se necessário, e autorize cada utilização
desse identificador. Não dependa de a ligação se lembrar da chamada anterior.

### Despacho e processamento paralelo

Se um despachante escolher entre extratores, utilize um mapeamento de formatos para processadores
com lista de permissões. Rejeite formatos não suportados, em vez de importar código dinamicamente ou
construir o nome de uma ferramenta a partir de dados arbitrários. Verifique novamente as permissões no
destino; o encaminhamento não delega autoridade.

Paralelize apenas trabalho independente. O exemplo `TaskGroup` cancela o trabalho
das tarefas irmãs quando um ramo obrigatório falha e não comunica sucesso até ambos os
ramos terminarem. Para distribuir entradas de tamanho variável, utilize uma fila e um número de trabalhadores limitados
em vez de criar uma tarefa por documento. Defina se são permitidos resultados parciais e represente-os explicitamente.
permitidos e represente-os explicitamente.

### Recuperação de erros e novas tentativas seguras

Repita uma dependência só de leitura apenas perante falhas transitórias documentadas, com
um número limitado de tentativas, um prazo limite global, recuo exponencial, jitter e quaisquer
`Retry-After` orientações aplicáveis. Não repita falhas de validação ou de permissões.
Identifique a origem e a atualidade de uma alternativa aprovada, em vez de
substituir silenciosamente dados por outros com semântica diferente.

No caso de operações de escrita, um tempo limite excedido ou um cancelamento não prova que a ação não foi
confirmada. Mantenha a mesma chave de operação estável, associe-a ao autor da chamada, à versão da ferramenta
e às entradas que definem o efeito e, em seguida, reconcilie o estado autoritativo antes de outra
tentativa. As continuações MRTR também não tornam idempotentes os efeitos secundários.
Proteja a integridade das continuações e imponha a utilização única ou a
deduplicação no servidor quando a aplicação o exigir.

## Lição complementar sobre conceção de ferramentas

[Conceber ferramentas que um modelo possa escolher e um cliente possa considerar fiáveis](./tool-design/README.md)
explora em maior profundidade os resultados estruturados, os limites de JSON Schema 2020-12, as
violações do esquema de saída, as regras para nomes de ferramentas, a ordem `tools/list` estável e a fixação de
definições revistas, para que uma descrição alterada seja recusada antes da utilização. Os testes são executados
offline com um cliente no mesmo processo:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Lição complementar sobre fiabilidade

[Novas tentativas seguras para ferramentas MCP: um padrão de sidecar de fiabilidade][sidecar] inclui
seis testes determinísticos de injeção de falhas que abrangem respostas perdidas, recuperação
após reinício, entradas alteradas, afirmações incertas e admissão concorrente.

Na raiz do repositório, execute:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

Estes auxiliares utilizam apenas Python e SQLite. São **código de aplicação
normal, não pontos de acesso MCP ao nível do protocolo**. Os testes aprovados demonstram o algoritmo
de recuperação, não a conformidade com o protocolo. A definição de ferramenta proposta no material complementar
ilustra um contrato de adaptador; o auxiliar não a regista nem valida.

Um ponto de controlo de uma operação constitui evidência do que a sua aplicação registou.
A leitura de confirmação autoritativa do destino estabelece o efeito externo.
Se essa evidência estiver ausente ou for contraditória, pare em vez de presumir que é seguro
repetir a operação.

## Otimização do desempenho

### Cache e limites de recursos

Meça antes de utilizar cache. O exemplo de documentos devolve, no máximo, 20 registos pequenos,
não mantém uma cache de resultados e utiliza um tempo limite para espera de bloqueio SQLite. Esse
tempo limite **não é** um prazo limite geral para a execução de consultas. O prazo limite do fluxo de trabalho do cliente
limita o tempo de espera; o cancelamento não garante que o processamento bloqueante da
base de dados pare imediatamente.

Para uma cache de resultados de produção, inclua no identificador da cache o âmbito de autorização,
os argumentos normalizados, a versão do esquema e a versão dos dados relevante.
Volte a autorizar o acesso à cache, limite o período de retenção e invalide-a após alterações.
Nunca reutilize para um inquilino o resultado em cache de outro inquilino.

As indicações de cache do protocolo constituem um contrato diferente. Respeite `ttlMs` e
`cacheScope` para descoberta, listas e recursos; não tornam automaticamente elegíveis para cache
resultados arbitrários de ferramentas. Devolva as listas de ferramentas por uma ordem determinística.

Limite a concorrência, o comprimento das filas, o tamanho das cargas, os agrupamentos de ligações e os prazos limite dos serviços a jusante.
Utilize um limitador de taxa atómico no limite de implementação adequado;
um contador local ao processo não constitui uma quota partilhada entre várias réplicas.

### Observabilidade e testes de carga

Mantenha o stdio `stdout` exclusivamente para mensagens MCP. Envie os diagnósticos para `stderr`
e utilize OpenTelemetry para rastreio estruturado. Não registe tokens, conteúdos de documentos
nem identificadores de utilizadores em bruto. Utilize etiquetas com cardinalidade limitada, como o nome da ferramenta
e o resultado, em vez de IDs de pedidos como etiquetas de métricas.

Registe distribuições de latência (por exemplo, p50, p95 e p99), débito, taxa de
erros, tempo de fila, memória, CPU e saturação dos serviços a jusante. Distinga os erros da aplicação
das falhas de transporte. Defina limiares de aceitação com base numa
carga de trabalho e num objetivo de serviço declarados, não numa média sem justificação.

Teste a carga no transporte real, com pedidos MCP válidos e dados de teste realistas.
Inclua um período de aquecimento, aumento gradual da carga, carga estável e recuperação. Verifique se os
resultados continuam corretos sob concorrência, limitação de taxa e falhas injetadas.
Um teste HTTP genérico contra uma `/execute` rota personalizada não demonstra interoperabilidade MCP
nem capacidade.

## Implementações de SDK com ligações ao código-fonte

Utilize projetos completos no [Módulo 04](../04-PracticalImplementation/README.md)
ao comparar o registo de SDK e a configuração do transporte entre linguagens:

- [Servidor Python](../../../04-PracticalImplementation/samples/python/server.py)
  e [cliente](../../../04-PracticalImplementation/samples/python/client.py).
- [Servidor TypeScript](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [Servidor JavaScript](../../../04-PracticalImplementation/samples/javascript/index.js).
- [Aplicação Java# ferramenta](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  e [anfitrião](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Aplicação Java](../04-PracticalImplementation/samples/java/containerapp/README.md).

Estes projetos têm dependências e requisitos de validação próprios.
Os testes do Módulo 08 não compilam nem certificam estes projetos. Consulte o README de cada projeto
para confirmar a revisão de destino e as instruções de configuração antes de o executar.

O exemplo local em Python utiliza as mesmas APIs reais de `MCPServer`, `@server.tool()`,
`Client`, e `StdioServerParameters` que o projeto Python. Não
introduz uma interface substituta, `ITool` classes de resposta de ferramenta inventadas nem
pontos de acesso REST personalizados apresentados como se fossem APIs do SDK MCP.

## Exercícios

Primeiro, utilize os testes existentes para responder a estas perguntas:

1. O que acontece quando uma das pesquisas obrigatórias falha?
2. Porque é que um teste local bem-sucedido não prova que um utilizador remoto está autorizado?
3. Se se perder a resposta à criação de um pedido, é seguro criar o pedido novamente?

Confirme as suas respostas: o fluxo de trabalho falha; o exemplo utiliza uma identidade de demonstração fixa
em vez de autenticação remota; e o resultado da escrita é desconhecido,
pelo que deve reconciliá-lo antes de repetir a operação.

Como extensão opcional, amplie o fluxo de trabalho de documentos para aceitar TXT, PDF
e DOCX através de referências a documentos explícitas e
autorizadas. Implemente primeiro um formato e, em seguida, acrescente:

1. Um esquema com entradas limitadas, saídas documentadas e erros para formatos não suportados.
2. Testes unitários de extração e classificação com dados de teste fictícios.
3. Um teste de integração do SDK que verifique a descoberta real e os resultados estruturados.
4. Um teste de falha que impeça a sumarização após uma falha na extração.
5. Um lote paralelo limitado, com uma política explícita para falhas parciais.
6. Uma conceção separada de idempotência e reconciliação antes de acrescentar qualquer operação de escrita.

Registe os comandos exatos e os resultados observados. Distinga o que testou
do que não testou. Um conjunto de dados de teste local não prova a autenticação,
o desempenho ou a implementação na nuvem em produção.

## Resumo

Ferramentas específicas e limitadas, bem como erros explícitos, facilitam os testes dos fluxos de trabalho.
Teste separadamente o comportamento da aplicação, as mensagens MCP reais e os controlos da
implementação. No caso de uma escrita de resultado incerto, verifique o destino antes de repetir a operação.

## Referências adicionais

- [especificação `2026-07-28` do MCP][spec]
- [Versionamento e compatibilidade][versioning]
- [Ferramentas, esquemas, resultados e erros][tools]
- [HTTP em fluxo][http]
- [Pedidos com várias rondas][mrtr]
- [Extensão Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Funcionalidades preteridas][deprecated]
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk)
- [Comunidade de programadores do Microsoft Foundry](https://aka.ms/foundrydevs)

## O que se segue

Anterior: [Implementação prática](../04-PracticalImplementation/README.md).
Opcional: [Novas tentativas seguras e sidecars de fiabilidade][sidecar] explora o caso de
escritas de resultado incerto em maior profundidade e regressa a esta lição.
Seguinte: [Estudos de caso](../09-CaseStudy/README.md).

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[versioning]: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
[changelog]: https://modelcontextprotocol.io/specification/2026-07-28/changelog
[tools]: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
[http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[mrtr]: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[deprecated]: https://modelcontextprotocol.io/specification/2026-07-28/deprecated
[sqlite]: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-placeholders
[sidecar]: ./reliability-sidecars/README.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->