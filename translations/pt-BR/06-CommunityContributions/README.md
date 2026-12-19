# Comunidade e contribuições

Esta lição tem como alvo [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermediário. **Tempo estimado:** 20–40 minutos, sem incluir a configuração.
O exercício prático opcional de [CSV](samples/python/README.md) leva aproximadamente
45–90 minutos, sem incluir a configuração.

**Antes de começar:** Conclua os [tópicos avançados do Módulo 05](../05-AdvancedTopics/README.md),
ou revise as lições conforme necessário. Você deve saber como um cliente MCP chama uma ferramenta de um
servidor e se sentir à vontade para ler funções Python e JSON. Para o exercício
opcional, você também precisa de um terminal e Python; o README de exemplo
fornece instruções de configuração.

[![Como contribuir com o MCP: ferramentas, documentação, código e muito mais](../../../translated_images/pt-BR/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Selecione a imagem para assistir à lição. Use o código-fonte versionado abaixo quando
o vídeo mostrar sintaxe de SDK ou procedimentos de contribuição mais antigos.

## Visão geral

Contribua com o Model Context Protocol (MCP) por meio de documentação, relatos de
problemas, correções do kit de desenvolvimento de software (SDK) e
servidores mantidos de forma independente. Esta lição combina orientações para a comunidade com uma ferramenta executável para
valores separados por vírgula (CSV), um formato de texto para dados tabulares.

Um SDK é uma biblioteca que ajuda você a implementar o protocolo. O exemplo usa o
Python SDK `mcp==2.3.0` e CPython `3.13.17`. A versão do pacote e a
revisão do protocolo são identificadores diferentes.

## Objetivos de aprendizagem

Ao final desta lição, você será capaz de:

- Encontrar a comunidade MCP e o canal de contribuição apropriados.
- Distinguir alterações na especificação de contribuições para SDKs e servidores.
- Executar e explorar uma ferramenta MCP personalizada.
- Preparar uma contribuição específica com evidências reproduzíveis.
- Explicar como compartilhar um servidor sem inventar uma API de pacote no nível do protocolo.

## O ecossistema da comunidade MCP

Responsáveis pela manutenção do protocolo e dos SDKs, autores de servidores, provedores de integrações
e usuários contribuem em repositórios diferentes. Comece pelo guia de contribuição do projeto,
em vez de presumir que um único processo se aplica a todos os casos.
Um **problema** descreve um problema ou uma proposta; uma **solicitação de pull (PR)** propõe
uma alteração específica para análise de outras pessoas. Um servidor expõe operações chamadas
**ferramentas**, e um cliente solicita essas operações em nome do host.

### Canais e recursos oficiais

- [Organização do MCP no GitHub](https://github.com/modelcontextprotocol)
- [Documentação do MCP](https://modelcontextprotocol.io/)
- [Especificação do MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Canais de comunicação do MCP](https://modelcontextprotocol.io/community/communication)
- [Grupos de trabalho e de interesse](https://modelcontextprotocol.io/community/working-interest-groups)
- [Servidores de referência](https://github.com/modelcontextprotocol/servers)
- [Visão geral dos SDKs oficiais](https://modelcontextprotocol.io/docs/sdk)
- [Registro do MCP](https://modelcontextprotocol.io/registry/about)

### Recursos da comunidade

Diretórios mantidos pela comunidade, como
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) e
[PulseMCP](https://www.pulsemcp.com/) ajudam você a descobrir projetos. Eles não são
evidências de que um servidor é seguro, mantido ou compatível com seu host.
Analise o código-fonte, o histórico de lançamentos, as permissões solicitadas e as evidências de testes.
Use a página oficial de comunicação para encontrar os canais de discussão atuais
em vez de confiar em um convite ou uma marcação não verificados.

## Contribuindo com o MCP

### Escolha a contribuição certa

Um **esquema** descreve a estrutura dos dados. Um **teste de regressão** detecta um
problema observado anteriormente caso ele volte a ocorrer.

| Contribuição | Evidências a incluir |
| --- | --- |
| Especificação ou esquema | Problema, revisão, discussão do grupo, protótipo |
| Correção de bug no SDK | Versão exata, reprodução, teste de regressão com falha |
| Documentação | Correção respaldada por fontes, links, exemplos executáveis |
| Nova ferramenta ou servidor | Versões, esquemas, limites, testes, instalação |
| Suporte à comunidade | Detalhes para reprodução sem dados privados |

Use o guia de contribuição da especificação para alterações no protocolo, o rastreador de problemas do SDK afetado para bugs do SDK e o guia do repositório de documentação
para correções na documentação. Servidores novos podem ficar em seus próprios repositórios.
para correções na documentação. Servidores novos podem ficar em seus próprios repositórios.

Documentação, triagem de problemas, testes, mentoria e melhorias de acessibilidade
também são contribuições valiosas. Siga o código de conduta, a licença, os
requisitos de contribuição e a política de divulgação de assistência de IA de cada repositório.

### Processo de contribuição para a especificação

O [guia oficial de contribuição](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
exige evidências concretas de implementação e direciona as propostas pelo processo de
[Proposta de Aprimoramento da Especificação (SEP) processo](https://modelcontextprotocol.io/community/sep-guidelines).
Discuta uma proposta com o grupo de trabalho relevante antes de redigi-la e
obtenha patrocínio antes de marcar uma solicitação de pull de SEP como pronta para análise.

Na data verificada, somente membros da `modelcontextprotocol` organização do GitHub
podem abrir solicitações de pull no repositório da especificação.
Quem não for membro deve usar os modelos de problemas ou os grupos de trabalho para que uma alteração seja
considerada. Essa restrição não é uma regra geral para SDKs ou repositórios de
servidores independentes; consulte os guias específicos de cada um.

### Configure o repositório-alvo

Para trabalhar na especificação, siga as instruções de
[configuração](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Use a versão do `.nvmrc` (Node) e as versões das dependências do (arquivo de lock), e não os
requisitos de ambiente de execução de um SDK não relacionado. Os nomes dos scripts abaixo foram verificados em
[`package.json` em `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Tarefa | Script upstream |
| --- | --- |
| Validar o código-fonte do esquema TypeScript | `npm run check:schema:ts` |
| Gerar novamente os artefatos do esquema | `npm run generate:schema` |
| Verificar a documentação | `npm run check:docs` |
| Formatar o código-fonte e a documentação | `npm run format` |
| Visualizar a documentação | `npm run serve:docs` |

O exercício local de CSV não executa esses comandos upstream. Alguns exigem um shell
compatível com POSIX, como Bash; consulte o guia upstream para seu
ambiente. Não edite manualmente os artefatos de esquema gerados.

## Exercício de contribuição: um servidor CSV local

Uma ferramenta MCP é uma operação exposta por um servidor, não uma subclasse de uma
"biblioteca padrão" definida pelo protocolo. Este exemplo criado para o currículo usa
o `MCPServer` oficial do Python SDK `@mcp.tool()` e APIs.

Abra o [exemplo executável e as instruções de configuração](samples/python/README.md).
O exercício é opcional: você pode ler as orientações de contribuição e continuar
para o Módulo 07 sem instalar nada. Ele se comunica por meio de entrada e saída
padrão (stdio), um canal local entre processos.
O código-fonte completo inclui:

- [Servidor](../../../06-CommunityContributions/samples/python/csv_server.py): resumir CSV, filtrar linhas por uma
  subcadeia literal ou converter linhas em registros compatíveis com JSON.
- [Cliente](../../../06-CommunityContributions/samples/python/client.py): iniciar o servidor por stdio, enviar
  solicitações de descoberta, listar a ferramenta e testar cada operação.
- [Testes](../../../06-CommunityContributions/samples/python/test_csv_server.py): verificar o comportamento do CSV, entradas limitadas,
  falhas visíveis e solicitações reais do protocolo.

O exercício aceita somente texto CSV. Ele não acessa URLs, lê arquivos locais,
carrega modelos nem exige pandas. A entrada é limitada a 16.384 bytes de UTF-8,
(uma codificação de caracteres), 100 linhas de dados e 32 colunas. Ele rejeita
cabeçalhos duplicados ou em branco e linhas com quantidades inconsistentes de campos. Os valores CSV permanecem
como strings: a conversão não infere
tipos numéricos, executa fórmulas nem modifica arquivos.

### Contribua com uma correção de bug

Suponha que um filtro CSV trate incorretamente o valor de busca de um usuário como uma
expressão regular. Uma `.` correspondência literal
corresponderia então a quase todas as linhas em vez de um
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) ponto final. O
exemplo captura o comportamento pretendido com uma chamada real à ferramenta. Este é um exercício do currículo, não uma afirmação
de que um SDK oficial contém esse bug.

Para contribuir com um projeto existente:

1. Reproduza o comportamento relatado em uma versão exata.
2. Adicione um teste de regressão específico que falhe antes da correção.
3. Faça a menor correção possível e execute as verificações prescritas pelo projeto.
4. Descreva a causa, o comportamento esperado e os resultados observados na sua PR.

### Amplie a ferramenta

Escolha uma melhoria, como selecionar um subconjunto de colunas. Defina o contrato de
entrada/e saída, mantenha os limites existentes, rejeite colunas desconhecidas
e adicione um teste com cliente real antes de alterar a implementação. Não retorne
uma mensagem de sucesso para uma operação que ainda não foi implementada.

O servidor já implementa resumo, filtragem e conversão. Uma operação de transformação
não é anunciada intencionalmente; adicioná-la é uma tarefa de extensão,
não um caminho inacabado oculto por uma resposta de sucesso.

### Entenda o comportamento atual do protocolo

O MCP `2026-07-28` transporta versão, identidade e capacidades em cada solicitação;
não usa uma negociação de inicialização nem um ID de sessão MCP. Consulte
[versionamento e compatibilidade](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

O cliente de exemplo solicita `server/discover` para perguntar ao servidor quais versões do protocolo
e capacidades ele aceita. Ele valida a resposta e seleciona a
revisão-alvo. Caso contrário, o cliente Python fixado pode usar um resultado de
descoberta criado localmente; portanto, a solicitação explícita verifica o servidor real. Em seguida, ele
lista a ferramenta e faz chamadas reais por stdio.

O SDK gera e valida o esquema de entrada da ferramenta (uma descrição dos
argumentos aceitos) a partir da assinatura da função anotada. A validação da aplicação
ainda impõe limites de bytes UTF-8 e de linhas.
CSV inválido retorna um resultado de ferramenta com erro, não dados inventados nem uma resposta
vazia bem-sucedida. Os testes também verificam a rejeição de uma revisão de protocolo sem suporte.

## Criando e compartilhando servidores MCP

### Use um SDK oficial

A [visão geral dos SDKs](https://modelcontextprotocol.io/docs/sdk) apresenta links para implementações por linguagem
e seus níveis de suporte. Para outra linguagem, comece pelos exemplos atuais
e pelos manifestos de pacotes, em vez de traduzir nomes de classes Python
para APIs imaginadas.

O exemplo executável deste módulo é em Python. Para outra linguagem, siga o
guia de contribuição do SDK e verifique a versão escolhida antes de publicar.

### Compartilhe código e instruções de instalação

Compartilhe um repositório de servidor com licença, dependências fixadas, código-fonte
executável, testes e um README. Documente o transporte, as revisões de protocolo
compatíveis, os esquemas de entrada/e saída, os casos de erro, as permissões e os limites de recursos.
Diferencie um processo stdio local de um serviço remoto.

Se for distribuir um pacote Python, siga o
[Guia do usuário de empacotamento do Python](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Use o fluxo de trabalho atual `pyproject.toml` e teste a instalação do
artefato compilado em um ambiente limpo. Não suponha que importar um pacote fictício
`mcp_tools` ou `mcp_server` implemente o SDK MCP. A dependência do SDK oficial
usada aqui é `mcp`.

Este exercício não publica um pacote, envia uma listagem ao registro nem implanta
um serviço remoto. Publicar exige uma identidade própria para o pacote, credenciais
e análise do lançamento. Nunca inclua credenciais no código-fonte ou nos logs.

### Use o Registro MCP existente

O [Registro MCP oficial](https://modelcontextprotocol.io/registry/about)
já oferece descoberta de metadados de servidores. Ele aponta para pacotes ou servidores remotos;
não é um host de pacotes nem um registro de chamadas individuais a ferramentas.
Atualmente, ele é documentado como uma prévia; portanto, confira o esquema atual e o
[guia de publicação](https://modelcontextprotocol.io/registry/quickstart)
antes de enviar metadados.

Para um projeto comunitário, considere melhorar a documentação ou criar um
diretório somente de leitura com base na API documentada. Não confunda uma demonstração de CRUD em memória
com um registro de produção. Publicar e excluir exigem verificação de identidade,
autorização, armazenamento persistente, controles contra abuso e um
responsável operacional. Uma listagem no registro não substitui a análise do servidor.

### Laboratório: descobrir não é o mesmo que confiar

[Descobrir não é o mesmo que confiar](discover-vs-trust/README.md) (45–60 min,
mais uma atividade opcional de 15 minutos) compara uma listagem do Registro, um Cartão de Servidor,
um `server/discover`e `tools/list`. Você valida um arquivo local `server.json`
com base em um esquema fixado e nos metadados do pacote, fixa definições de ferramentas para que uma
descrição alterada exija uma nova aprovação e mantém a descoberta separada da
permissão. A [comparação de extensões](discover-vs-trust/extensions-comparison.md)
identifica Skills, Server Cards e Events com seus estágios de ciclo de vida publicados.
Nada é publicado em um registro real.

## Colaboração e boas práticas de compartilhamento

Mantenha as solicitações de pull específicas e responda às análises de forma construtiva. Uma boa
análise verifica:

- **Clareza:** outro colaborador consegue instalar e entender o exemplo?
- **Correção:** os testes cobrem o comportamento real do protocolo e os caminhos de falha?
- **Compatibilidade:** o SDK, o ambiente de execução e a revisão do protocolo estão especificados?
- **Permissões:** o acesso a dados, as chamadas externas e os efeitos colaterais estão claros?
- **Completude:** as dependências, limitações e comandos estão documentados?

Relate preocupações de segurança em particular, seguindo a política de segurança
do projeto-alvo. Não publique detalhes não divulgados, tokens, dados privados de CSV nem
logs confidenciais de reprodução em um problema público ou PR.

## Principais conclusões

- Escolha o repositório certo e siga o processo de contribuição vigente.
- Use APIs de SDKs oficiais e identifique com honestidade os exemplos do currículo.
- Teste operações bem-sucedidas e falhas pelo transporte real.
- Compartilhe evidências reproduzíveis, não alegações de que exemplos não executados funcionam.
- Separe a distribuição de pacotes, a descoberta de servidores e a invocação de ferramentas.

## Verifique sua compreensão

1. Um servidor retorna as linhas erradas para um filtro literal. Onde você relataria
   o problema e que evidências ajudariam uma pessoa mantenedora a reproduzi-lo?
2. Por que uma listagem de registro não prova que é seguro executar um servidor?
3. Por que o exemplo solicita explicitamente `server/discover`?

<details>
<summary>Respostas sugeridas</summary>

1. Use o rastreador de problemas desse servidor e inclua a versão, uma entrada pequena e não confidencial,
   o resultado esperado, o resultado obtido e as etapas para reproduzir o problema.
2. Uma listagem descreve um servidor; ela não valida de forma independente o código,
   as permissões, a manutenção ou a compatibilidade dele.
3. A solicitação verifica as versões e os recursos anunciados pelo servidor real,
   em vez de depender do resultado de descoberta criado localmente pelo cliente.

</details>

Para praticar, execute o [exercício opcional de CSV](samples/python/README.md), depois
experimente o aprimoramento em [Estender a ferramenta](#extend-the-tool). Se você compartilhar uma
alteração, siga a política de contribuição do projeto de destino.

## Recursos adicionais

- [SDK do Python `v2.3.0` código-fonte](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Guia de contribuição do SDK do Python](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [Projetos da comunidade MCP](https://github.com/topics/model-context-protocol)

## O que vem a seguir

Anterior: [Tópicos avançados](../05-AdvancedTopics/README.md) |
Prática opcional: [Exemplo local de CSV](samples/python/README.md) |
Próximo: [Lições da adoção inicial](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->