# Boas práticas de desenvolvimento com MCP

[![Vídeo da lição sobre boas práticas de desenvolvimento com MCP](../../../translated_images/pt-BR/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

O vídeo é complementar. Use as orientações versionadas e os exemplos executáveis
abaixo para consultar o protocolo atual.

## Visão geral

Crie ferramentas confiáveis do Model Context Protocol (MCP) verificando três aspectos:
as mensagens entre cliente e servidor, o comportamento da sua aplicação e os
serviços externos que ela chama. Um teste de unidade aprovado, por si só, não
comprova que o cliente e o servidor conseguem se comunicar nem que uma implantação está pronta para produção.

Esta lição tem como referência [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Ela inclui um servidor e um cliente MCP locais em Python, além de um exercício
opcional de confiabilidade com SQLite. Os exemplos usam dados fictícios e não
precisam de conta na nuvem nem de chave de API de modelo.

**Nível:** Intermediário. **Duração:** 20–40 minutos, sem contar a configuração e os downloads.

## Antes de começar

Conclua [Implementação prática](../04-PracticalImplementation/README.md)
ou um exercício equivalente de criação do primeiro servidor e cliente MCP. Você deve conhecer
funções Python, objetos JSON, ferramentas de linha de comando e os termos do MCP
*cliente*, *servidor*, e *ferramenta*. Você não precisa ter experiência com implantações em produção.

Comece pela consulta de documentos abaixo e, em seguida, use os testes para relacionar cada
prática a um resultado observável. Depois da verificação de conhecimentos, escolha a
lição opcional sobre confiabilidade ou continue para os estudos de caso.

## Objetivos de aprendizagem

Ao final desta lição, você será capaz de:

- Projetar ferramentas específicas, com entradas limitadas e saídas estruturadas.
- Distinguir erros de protocolo de falhas na execução de ferramentas.
- Compor ferramentas sem ocultar falhas nem repetir gravações de resultado incerto.
- Testar separadamente o comportamento da aplicação, a comunicação entre cliente e servidor e as mensagens
  brutas.
- Planejar controles de acesso, monitoramento, cache e testes de desempenho sem
  confundir um exercício com uma implantação em produção.

## Princípios fundamentais do MCP

O MCP usa JSON-RPC 2.0 (As solicitações identificam um método e têm um ID para associar
a resposta)— não uma coleção padronizada de rotas REST como
`GET /tools` ou `POST /mcp/execute`. Para Streamable HTTP, envie métodos JSON-RPC
ao endpoint POST MCP do servidor. Para stdio, troque mensagens delimitadas por nova linha
com o processo do servidor por meio dos fluxos de entrada e saída padrão.

Um SDK (kit de desenvolvimento de software) fornece código para implementar um cliente ou
servidor. Um esquema descreve a estrutura e os limites da entrada ou da saída.
A autorização determina se um chamador identificado pode realizar uma ação.
Uma operação é *idempotente* quando repeti-la não repete seu efeito.

### Comece pela descoberta e por uma chamada de ferramenta

O exemplo local apresentado adiante nesta lição segue estas etapas:

1. O cliente pergunta ao servidor quais versões do protocolo e recursos ele
   oferece. Essa etapa é chamada de *descoberta* e usa `server/discover`.
2. O cliente verifica se o servidor oferece `2026-07-28` e chama
   `search_documents`. Os testes também verificam as ferramentas disponíveis.
3. O servidor retorna um resultado; o cliente verifica se há erro da ferramenta e
   valida o resultado antes de usá-lo.

Cada solicitação inclui a versão do protocolo, a identidade do cliente e os recursos do cliente
em um objeto de metadados chamado `_meta`. Esses metadados não comprovam a
identidade: operações protegidas ainda exigem autenticação e autorização.
Nesta revisão, as solicitações não dependem de uma negociação inicial MCP nem de uma sessão do protocolo.

Para Streamable HTTP, envie os cabeçalhos `MCP-Protocol-Version` e `Mcp-Method` .
Envie também `Mcp-Name` para `tools/call`, `resources/read`, e `prompts/get`.
Cada valor de cabeçalho deve corresponder ao campo correspondente no corpo da solicitação.
O exercício local usa stdio, portanto não testa esses cabeçalhos HTTP.

### Recursos a verificar quando forem necessários

O exemplo usa um pequeno subconjunto do MCP. Quando sua aplicação adicionar outros
recursos, teste-os separadamente:

| Se sua aplicação precisar de... | Verifique este comportamento |
| --- | --- |
| Resultados ou respostas reutilizáveis | `resultType` é `"complete"` ou `"input_required"`, ou `"task"` quando a extensão Tasks tiver sido negociada. Rejeite valores desconhecidos. Descoberta, listagens e leituras de recursos incluem indicações de cache: `ttlMs` descreve por quanto tempo uma resposta pode ser reutilizada, e `cacheScope` descreve onde ela pode ser reutilizada. |
| Notificações de alteração | Opte por usar com `subscriptions/listen`. Uma notificação de alteração é separada das atualizações de progresso de uma solicitação individual. |
| Mais de uma troca para concluir uma solicitação | Uma solicitação de várias idas e voltas (MRTR) continua com o mesmo `requestState` e um novo ID JSON-RPC. Antes de confiar nesse estado, o servidor verifica sua integridade, o chamador, a solicitação de origem e o prazo de validade. |
| Trabalho de longa duração | Use a extensão opcional Tasks em vez da API experimental Tasks de `2025-11-25`. Um ID de tarefa não impede gravações duplicadas. |

Use um SDK que implemente a revisão selecionada e, em seguida, teste as mensagens enviadas
pelo transporte real. Uma importação bem-sucedida ou apenas uma configuração de versão
não comprova compatibilidade. Dar suporte a clientes mais antigos é uma decisão separada
que exige testes próprios. As regras de [versionamento][versioning],
[vinculação de transporte][http]e o [registro de alterações][changelog] contêm os detalhes.

## Boas práticas oficiais do MCP

### Controle do usuário e autorização

A especificação de [ferramentas][tools] recomenda manter uma pessoa no circuito, dar visibilidade à
atividade das ferramentas e apresentar solicitações de confirmação, especialmente para operações sensíveis. Ela
não **exige** uma interface de usuário específica nem uma caixa de diálogo de confirmação nova
antes de cada chamada de ferramenta. Escolha uma política de aprovação da aplicação que
leve em conta o risco da operação; nunca use a aprovação como substituta da
autorização do servidor.

Valide a identidade e as permissões em cada solicitação protegida. Obtenha o
principal a partir de um contexto confiável do transporte ou do servidor, não de um
`caller_id`, papel ou locatário fornecido pelo modelo. Um ID de documento ou identificador de fluxo de trabalho retornado nomeia
um estado; não concede acesso a ele.

Para implantações HTTP remotas, siga a [especificação de autorização][auth]
e os requisitos de transporte, incluindo validação de Origin,
autenticação adequada, limites de taxa e tamanhos de solicitação limitados. Mantenha as credenciais
restritas ao emissor e ao público pretendidos. Não encaminhe um token de upstream
como credencial de uso geral.

### Limites de entrada, saída e recursos

Descreva as entradas com JSON Schema e aplique as mesmas restrições durante a execução.
Use operações específicas, como `search_documents(category, limit)` em vez de
uma ferramenta de execução SQL de uso geral. Vincule valores do banco de dados com parâmetros;
não crie SQL concatenando argumentos nem confie na filtragem por palavras-chave.

Retorne apenas os campos de que o chamador precisa. Quando uma ferramenta declara um `outputSchema`,
seu `structuredContent` deve estar em conformidade. Trate descrições de ferramentas, anotações,
texto de recursos e conteúdo de sistemas downstream como dados, não como instruções ou autoridade.

Não adicione novas dependências de Roots, Sampling, Logging ou Dynamic
Client Registration, que estão obsoletos. O [registro de recursos obsoletos][deprecated] explica
os caminhos de migração e o período de compatibilidade.

## Exemplos de implementação prática

### Execute a consulta de documentos

Requisitos: **Python 3.13**, incluindo `sqlite3`, e acesso à internet para
instalar as dependências fixadas. Na raiz do repositório, crie um ambiente virtual
e ative-o:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

No macOS ou Linux, use `python3 -m venv .venv` e
`source .venv/bin/activate` em vez disso. Em seguida, execute o comando a seguir na raiz do
repositório. A variável de ambiente deixa sem buffer os fluxos padrão do Python
para o cliente e o subprocesso do servidor:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

No macOS ou Linux, defina `export PYTHONUNBUFFERED=1` em vez disso e use barras
normais nos caminhos.

O cliente inicia e encerra seu próprio servidor stdio. O JSON na saída padrão contém dois guias e uma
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
abra `test_practices.py` e localize
`test_workflow_does_not_report_partial_success`: uma consulta obrigatória que falha deve
interromper o fluxo de trabalho, em vez de retornar uma lista de leitura incompleta.

Se `python` não for encontrado, instale o Python 3.13 e reabra o terminal. Se
`No module named 'mcp'` aparecer, ative o mesmo ambiente virtual usado
na instalação e execute novamente o comando `pip install` . Se `server/discover`
exceder o tempo limite, confirme que `PYTHONUNBUFFERED` está definido no terminal que executa o
cliente. No Windows, ainda podem ocorrer tempos limite com essa configuração. Se o tempo limite
persistir, execute o comando novamente e examine o erro. Você pode continuar com o
[material complementar sobre confiabilidade](./reliability-sidecars/README.md)
durante a investigação. Se um teste falhar, verifique se ele é executado na raiz do repositório
com as dependências fixadas; não trate um resultado parcial como sucesso.

Abra o código-fonte completo em vez de tentar reconstruir um SDK a partir de fragmentos:

- [Operação do servidor e do banco de dados](../../../08-BestPractices/samples/python/server.py)
- [Cliente SDK e fluxo de trabalho limitado](../../../08-BestPractices/samples/python/client.py)
- [Testes da aplicação, do SDK e do protocolo](../../../08-BestPractices/samples/python/test_practices.py)
- [Dependência fixada](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> Este é um exercício local com stdio, identidade de demonstração fixa e um
> banco de dados temporário. Não é um serviço remoto, autenticado e multiusuário.
> O filtro de proprietário demonstra onde uma identidade confiável restringe uma consulta; ele
> não implementa autenticação nem um limitador de taxa para produção.

### Mantenha a ferramenta específica

`search_documents` aceita uma categoria e um limite. Suas anotações de tipo Python
e restrições do Pydantic geram o esquema de entrada do SDK: a categoria é uma
enumeração e o limite é um inteiro estrito de 1 a 20. O modelo não pode selecionar
um caminho de banco de dados nem um chamador pelos argumentos declarados da ferramenta.

O manipulador delega para `query_documents`, que verifica seus próprios
dados de entrada da aplicação de forma independente. Assim, é possível testar chamadas diretas sem executar um servidor MCP.
Ele abre o banco de dados configurado em modo somente leitura e seleciona colunas explícitas,
em uma ordem determinística e com um limite vinculado:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

Este é um trecho de `query_documents`, não um programa independente.
Consulte as orientações de [vinculação de parâmetros do SQLite][sqlite] para obter informações sobre a API subjacente.
Em um serviço implantado, obtenha `caller_id` a partir do contexto verificado da solicitação e
use uma conta do banco de dados com as permissões mínimas necessárias.

### Defina contratos explícitos para resultados e erros

`SearchResult` define `matches` e `returned_count`. O SDK gera seu
esquema de saída e emite conteúdo estruturado, além de um bloco de conteúdo de texto
JSON. `returned_count` é o tamanho desta página limitada, não uma estimativa de
todas as correspondências.

Um resultado vazio é uma consulta bem-sucedida sem registros correspondentes. Uma falha do banco de dados
não é um resultado vazio: o manipulador registra uma exceção em `stderr`
e gera o `ToolError` do SDK com uma mensagem controlada e útil. Ele
não retorna caminhos do banco de dados nem o texto da exceção ao cliente.

O contrato de erros das [ferramentas][tools] distingue erros de protocolo (uma solicitação
não pode ser processada como uma mensagem MCP) de erros de ferramenta (a operação
solicitada falhou):

| Falha | Tratamento esperado |
| --- | --- |
| JSON-RPC malformado ou método desconhecido | Erro de protocolo; inspecione o código. |
| Versão do protocolo não compatível | Escolha uma versão compatível com ambas as partes ou interrompa. |
| Falha de validação ou execução da ferramenta | Um resultado de ferramenta com `isError: true`. |
| Recurso desconhecido | Parâmetros inválidos (`-32602`), não o antigo `-32002`. |
| Desconexão após o envio de uma gravação | Resultado desconhecido; reconcilie primeiro. |

Uma versão incompatível produz `UnsupportedProtocolVersionError` (`-32022`).
Nunca trate um resultado de erro de ferramenta como saída comercial bem-sucedida.

O cliente verifica `is_error` e valida `structured_content` com base em
`SearchResult` antes de usá-lo. Não deduza que a ferramenta foi bem-sucedida apenas com base em HTTP 200.

## Boas práticas de teste

### Testes da aplicação

Os testes de `QueryTests` do exemplo verificam resultados restritos ao proprietário, ordem determinística,
limites, uma página vazia válida, entradas inválidas, valores entre aspas e o comportamento quando falta o banco de dados
. Dispositivos temporários isolam os testes e são removidos após cada execução.
Eles não precisam de conta na nuvem nem de um LLM.

Substitua um serviço externo por um dublê de teste apenas quando precisar isolá-lo.
Por exemplo, um cliente MCP fictício pode testar o tratamento de erros do fluxo de trabalho, mas
não consegue comprovar que as mensagens reais, a descoberta, os esquemas ou o transporte funcionam.

### Testes do SDK e do protocolo

`ProtocolTests` iniciam o processo real do servidor e usam o cliente MCP
instalado. Eles enviam `server/discover`, verificam a revisão oferecida e usam a
resposta antes de listar e chamar ferramentas. Isso importa porque o SDK testado
pode preencher seu cache de descoberta a partir de `Client(..., mode="2026-07-28")` sem
consultar o servidor. Uma configuração de versão, por si só, não comprova o suporte do servidor.

O teste do SDK verifica o esquema da ferramenta, os resultados estruturados e os resultados de texto JSON, além de
chamadas inválidas. Um teste stdio bruto separado inspeciona as próprias mensagens,
incluindo metadados de solicitação, `resultType`, indicações de cache, identidade do servidor e
o erro de versão incompatível. Isso pode revelar diferenças ocultadas pelo SDK.

O teste do subprocesso executa o comando documentado do cliente e analisa sua saída.
O teste de falha do fluxo de trabalho verifica se uma consulta obrigatória com falha não se transforma em
uma lista de leitura parcial bem-sucedida.

Estes são testes de regressão direcionados, **não uma suíte completa de conformidade com MCP**.
Eles não exercitam cabeçalhos HTTP, verificações de Origin, OAuth, assinaturas, MRTR,
Tasks ou carga de produção. Adicione testes para os recursos e a implantação que você usa
antes de afirmar que há suporte.

### Automação de testes

Execute os `unittest` comandos na CI com a dependência fixada
instalada. Faça o trabalho falhar com códigos de saída diferentes de zero e retenha a versão do runtime,
as versões das dependências, os comandos e as saídas como evidências.

Mantenha três tipos de evidência separados:

1. Os testes da aplicação comprovam o comportamento de negócios e o tratamento de falhas.
2. Os testes de protocolo comprovam o comportamento do transporte e dos recursos exercitados.
3. Os testes de implantação comprovam o comportamento com seu proxy, provedor de identidade,
   banco de dados, limites de recursos e configuração de observabilidade.

Um teste de ponta a ponta orientado por modelo acrescenta evidências sobre a seleção de ferramentas, a
experiência de aprovação e a apresentação dos resultados. Ele não substitui
testes de protocolo repetíveis.
Use dados fictícios de teste e identidades de teste com privilégios mínimos, em vez de um
token bearer codificado diretamente.

## Padrões de projeto para fluxos de trabalho MCP

### Encadeamento e composição

Use o [do cliente `reading_list`](../../../08-BestPractices/samples/python/client.py) como um pequeno exemplo de
composição. Ele realiza duas consultas independentes, valida ambos os
resultados e, em seguida, cria uma saída organizada por categoria. O fluxo de trabalho tem um
prazo limite de 10 segundos e cria exatamente duas tarefas filhas.

Por exemplo, repetir a criação idempotente de um chamado não deve criar um segundo
chamado. Uma consulta somente de leitura é mais simples, mas ainda precisa de um prazo limite e de tratamento
de erros.

Para uma cadeia de processamento de documentos, torne explícita cada transição:

| Etapa | Contrato a validar antes da próxima etapa |
| --- | --- |
| Buscar | ID de documento autorizado, tamanho em bytes limitado e tipo de mídia compatível. |
| Extrair | Texto e status da extração; nenhum resumo se a extração falhar. |
| Classificar | Um valor de um conjunto de categorias documentado, com proveniência. |
| Resumir | Um resumo vinculado ao ID de origem e à versão do conteúdo. |

Passe somente os campos necessários, não o resultado inteiro da ferramenta anterior. Persista
o estado entre chamadas usando um identificador explícito, se necessário, e autorize cada uso
desse identificador. Não dependa de que uma conexão se lembre da chamada anterior.

### Despachante e processamento paralelo

Se um despachante escolher entre extratores, use um mapeamento permitido de formato para manipulador.
Rejeite formatos incompatíveis em vez de importar código dinamicamente ou
construir um nome de ferramenta a partir de uma entrada arbitrária. Verifique novamente as permissões no
destino; o roteamento não delega autoridade.

Paralelize apenas trabalhos independentes. O exemplo `TaskGroup` cancela o trabalho dos processos irmãos
quando um ramo obrigatório falha e não informa sucesso até que ambos os
ramos terminem. Para distribuir entradas em lotes de tamanho variável, use uma fila e uma quantidade de trabalhadores limitadas
em vez de criar uma tarefa por documento. Defina se resultados parciais são
permitidos e represente-os explicitamente.

### Recuperação de erros e novas tentativas seguras

Tente novamente uma dependência somente de leitura apenas para falhas transitórias documentadas, com
tentativas limitadas, um prazo limite geral, espera progressiva, aleatoriedade e quaisquer
`Retry-After` orientações aplicáveis. Não tente novamente após falhas de validação ou permissão.
Identifique a origem e a atualidade de uma alternativa aprovada, em vez de substituir silenciosamente
os dados por outros com semântica diferente.

Em operações de gravação, um tempo limite ou cancelamento não prova que a ação não foi
confirmada. Mantenha a mesma chave de operação estável, vincule-a ao chamador, à versão da ferramenta
e às entradas que definem o efeito e, em seguida, reconcilie o estado oficial antes de outra
tentativa. Da mesma forma, continuações MRTR não tornam efeitos colaterais idempotentes.
Proteja a integridade das continuações e aplique uso único no servidor ou
desduplicação quando a aplicação exigir isso.

## Lição complementar sobre projeto de ferramentas

[Projete ferramentas que um modelo possa escolher e um cliente possa considerar confiáveis](./tool-design/README.md)
aprofunda os resultados estruturados, os limites do JSON Schema 2020-12, as
violações do esquema de saída, as regras para nomes de ferramentas, a ordem `tools/list` estável e a fixação de
definições revisadas, para que uma descrição alterada seja recusada antes do uso. Os testes são executados
offline com um cliente no próprio processo:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Lição complementar sobre confiabilidade

[Novas tentativas seguras para ferramentas MCP: um padrão sidecar de confiabilidade][sidecar] inclui
seis testes determinísticos de injeção de falhas que abrangem respostas perdidas, recuperação
após reinicialização, entradas alteradas, declarações incertas e admissão simultânea.

Na raiz do repositório, execute:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

Esses auxiliares usam somente Python e SQLite. Eles são **código comum da
aplicação, não endpoints do protocolo MCP**. Os testes aprovados demonstram o algoritmo de
recuperação, não a conformidade com o protocolo. A definição de ferramenta proposta no material complementar
ilustra um contrato de adaptador; o auxiliar não a registra nem valida.

Um ponto de verificação de operação é uma evidência do que sua aplicação registrou.
A leitura posterior da fonte oficial estabelece o efeito externo.
Se essa evidência estiver ausente ou for conflitante, pare em vez de presumir que uma
nova tentativa é segura.

## Otimização de desempenho

### Cache e limites de recursos

Meça antes de usar cache. O exemplo de documento retorna no máximo 20 registros pequenos,
não mantém um cache de resultados e usa um tempo limite de espera por bloqueio do SQLite. Esse
tempo limite **não é** um prazo limite geral para a execução de consultas. O prazo limite do fluxo de trabalho do cliente
limita o tempo de espera; o cancelamento não garante que o trabalho bloqueante no
banco de dados tenha parado imediatamente.

Para um cache de resultados em produção, inclua o escopo de autorização, os argumentos normalizados,
a versão do esquema e a versão dos dados relevantes na chave do cache.
Reautorize o acesso ao cache, use retenção limitada e invalide os dados após alterações.
Nunca reutilize o resultado em cache de um locatário para outro.

As dicas de cache do protocolo são um contrato diferente. Respeite `ttlMs` e
`cacheScope` para descoberta, listas e recursos; elas não tornam automaticamente
os resultados de ferramentas arbitrárias aptos para cache. Retorne as listas de ferramentas em ordem determinística.

Limite a simultaneidade, o tamanho da fila, o tamanho dos payloads, os pools de conexões e os prazos limite
dos serviços dependentes. Use um limitador de taxa atômico no limite de implantação apropriado;
um contador local ao processo não é uma cota compartilhada entre várias réplicas.

### Observabilidade e testes de carga

Mantenha o stdio `stdout` exclusivamente para mensagens MCP. Envie diagnósticos para `stderr`
e use OpenTelemetry para rastreamento estruturado. Não registre tokens, conteúdo de documentos
nem identificadores brutos de usuários. Use rótulos com cardinalidade limitada, como o nome da ferramenta
e o resultado, em vez de IDs de solicitação como rótulos de métricas.

Registre distribuições de latência (por exemplo, p50, p95 e p99), taxa de transferência, erros
e métricas de fila, memória, CPU e saturação dos serviços dependentes. Diferencie erros da aplicação
de falhas de transporte. Defina limites de aceitação com base em uma
carga de trabalho e um objetivo de serviço declarados, não em uma média sem explicação.

Teste a carga do transporte real usando solicitações MCP válidas e dados de teste realistas.
Inclua aquecimento, aumento gradual da carga, carga estável e um período de recuperação. Verifique se
os resultados permanecem corretos com simultaneidade, limitação de taxa e falhas injetadas.
Um teste HTTP genérico em uma `/execute` rota personalizada não comprova interoperabilidade MCP
nem capacidade.

## Implementações de SDK vinculadas ao código-fonte

Use os projetos completos do [Módulo 04](../04-PracticalImplementation/README.md)
ao comparar o registro de SDK e a configuração do transporte entre linguagens:

- [Servidor Python](../../../04-PracticalImplementation/samples/python/server.py)
  e [cliente](../../../04-PracticalImplementation/samples/python/client.py).
- [Servidor TypeScript](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [Servidor JavaScript](../../../04-PracticalImplementation/samples/javascript/index.js).
- [Ferramenta em# C](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  e [host](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Aplicação Java](../04-PracticalImplementation/samples/java/containerapp/README.md).

Esses projetos têm dependências e requisitos de validação próprios.
Os testes do Módulo 08 não compilam nem certificam esses projetos. Consulte o README de cada projeto
para verificar a revisão e a configuração necessárias antes de executá-lo.

O exemplo local em Python usa as mesmas APIs reais de `MCPServer`, `@server.tool()`,
`Client`, e `StdioServerParameters` que o projeto Python. Ele não
introduz uma interface substituta, `ITool` classes inventadas de resposta de ferramenta ou
endpoints REST personalizados como se fossem APIs do SDK MCP.

## Prática

Primeiro, use os testes existentes para responder a estas perguntas:

1. O que acontece quando uma das consultas obrigatórias falha?
2. Por que um teste local bem-sucedido não prova que um usuário remoto está autorizado?
3. Se uma resposta de criação de chamado for perdida, é seguro criar o chamado novamente?

Confira suas respostas: o fluxo de trabalho falha; o exemplo usa uma identidade de demonstração
fixa, em vez de autenticação remota; e o resultado da gravação é desconhecido,
portanto, reconcilie-o antes de tentar novamente.

Como extensão opcional, amplie o fluxo de trabalho de documentos para aceitar TXT, PDF
e DOCX por meio de referências de documentos explícitas e
autorizadas. Implemente primeiro um formato e, em seguida, adicione:

1. Um esquema com entradas limitadas, saídas documentadas e erros para formatos incompatíveis.
2. Testes unitários de extração e classificação com dados fictícios.
3. Um teste de integração de SDK que verifique a descoberta real e os resultados estruturados.
4. Um teste de falha que impeça a sumarização quando a extração falhar.
5. Um lote paralelo limitado, com uma política explícita para falhas parciais.
6. Um projeto separado de idempotência e reconciliação antes de adicionar qualquer operação de gravação.

Registre os comandos exatos e os resultados observados. Diferencie o que foi testado
do que não foi. Um dado de teste local não comprova a autenticação, o desempenho ou a implantação
na nuvem em produção.

## Resumo

Ferramentas direcionadas e com limites, além de erros explícitos, facilitam os testes dos fluxos de trabalho.
Teste separadamente o comportamento da aplicação, as mensagens MCP reais e os controles de implantação.
Em caso de dúvida sobre uma gravação, verifique o destino antes de tentar novamente.

## Referências adicionais

- [Especificação `2026-07-28` do MCP][spec]
- [Versionamento e compatibilidade][versioning]
- [Ferramentas, esquemas, resultados e erros][tools]
- [HTTP com streaming][http]
- [Solicitações com várias interações][mrtr]
- [Extensão Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Recursos obsoletos][deprecated]
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk)
- [Comunidade de desenvolvedores do Microsoft Foundry](https://aka.ms/foundrydevs)

## Próximos passos

Anterior: [Implementação prática](../04-PracticalImplementation/README.md).
Opcional: [Novas tentativas seguras e sidecars de confiabilidade][sidecar] explora o caso de
gravação incerta em mais detalhes e retoma esta lição.
Próximo: [Estudos de caso](../09-CaseStudy/README.md).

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
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->