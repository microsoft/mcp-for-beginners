# Comunidade e contribuições

Esta lição tem como alvo a [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermédio. **Tempo estimado:** 20–40 minutos, sem contar com a configuração.
O exercício opcional de [exercício prático de CSV](samples/python/README.md) demora cerca de
45–90 minutos, sem contar com a configuração.

**Antes de começar:** Conclua o [tópicos avançados do Módulo 05](../05-AdvancedTopics/README.md),
ou reveja as respetivas lições conforme necessário. Deve saber como um cliente MCP invoca uma
ferramenta do servidor e sentir-se à vontade a ler funções Python e JSON. Para o
exercício opcional, também precisa de um terminal e Python; o README de exemplo
contém instruções de configuração.

[![Como contribuir para o MCP: ferramentas, documentação, código e muito mais](../../../translated_images/pt-PT/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Selecione a imagem para ver a lição. Utilize a fonte com versão indicada abaixo quando
o vídeo apresentar sintaxe do SDK ou procedimentos de contribuição mais antigos.

## Visão geral

Contribua para o Model Context Protocol (MCP) através de documentação, relatórios de
erros, correções do kit de desenvolvimento de software (SDK) e servidores mantidos de forma independente. Esta lição combina orientações para a comunidade com uma ferramenta executável para
valores separados por vírgulas
CSV (um formato de texto para dados tabulares).

Um SDK é uma biblioteca que ajuda a implementar o protocolo. O exemplo utiliza o
SDK de Python `mcp==2.3.0` e o CPython `3.13.17`. A versão do respetivo pacote e a
revisão do protocolo são identificadores diferentes.

## Objetivos de aprendizagem

No final desta lição, será capaz de:

- Encontrar a comunidade e o canal de contribuição MCP adequados.
- Distinguir alterações à especificação de contribuições para SDKs e servidores.
- Executar e explorar uma ferramenta MCP personalizada.
- Preparar uma contribuição específica com provas reproduzíveis.
- Explicar como partilhar um servidor sem inventar uma API de pacote ao nível do protocolo.

## O ecossistema da comunidade MCP

Os responsáveis pelo protocolo, os responsáveis pelos SDKs, os autores de servidores, os fornecedores de integrações
e os utilizadores contribuem em repositórios diferentes. Comece pelo guia de
contribuição do projeto, em vez de presumir que existe um único processo aplicável a todos.
Um **issue** descreve um problema ou uma proposta; um **pull request (PR)** propõe
uma alteração específica para que outras pessoas a revejam. Um servidor disponibiliza operações chamadas
**ferramentas**, e um cliente solicita essas operações em nome do respetivo anfitrião.

### Canais e recursos oficiais

- [Organização do MCP no GitHub](https://github.com/modelcontextprotocol)
- [Documentação do MCP](https://modelcontextprotocol.io/)
- [Especificação do MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Canais de comunicação do MCP](https://modelcontextprotocol.io/community/communication)
- [Grupos de trabalho e de interesse](https://modelcontextprotocol.io/community/working-interest-groups)
- [Servidores de referência](https://github.com/modelcontextprotocol/servers)
- [Descrição geral dos SDKs oficiais](https://modelcontextprotocol.io/docs/sdk)
- [MCP Registry](https://modelcontextprotocol.io/registry/about)

### Recursos da comunidade

Diretórios mantidos pela comunidade, como
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) e
[PulseMCP](https://www.pulsemcp.com/) ajudam a descobrir projetos. Não constituem
provas de que um servidor é seguro, mantido ou compatível com o seu anfitrião.
Analise o código-fonte, o histórico de versões, as permissões solicitadas e as provas de testes.
Utilize a página de comunicação oficial para encontrar os canais de discussão atuais,
em vez de confiar num convite ou numa etiqueta não verificados.

## Contribuir para o MCP

### Escolha o tipo de contribuição adequado

Um **esquema** descreve a estrutura dos dados. Um **teste de regressão** deteta um problema
observado anteriormente caso volte a ocorrer.

| Contribuição | Provas a incluir |
| --- | --- |
| Especificação ou esquema | Problema, revisão, discussão no grupo, protótipo |
| Correção de erro no SDK | Versão exata, reprodução, teste de regressão falhado |
| Documentação | Correção sustentada por fontes, ligações, exemplos executáveis |
| Nova ferramenta ou servidor | Versões, esquemas, limites, testes, instalação |
| Apoio à comunidade | Detalhes de reprodução sem dados privados |

Utilize o guia de contribuição da especificação para alterações ao protocolo, o
rastreador de issues do SDK afetado para erros do SDK e o guia do repositório de documentação
para correções à documentação. Os servidores novos podem residir nos seus próprios repositórios.

A documentação, a triagem de issues, os testes, a mentoria e as melhorias de acessibilidade
também são contribuições valiosas. Respeite o código de conduta, a licença,
os requisitos de contribuição e a política de divulgação de assistência por IA de cada repositório.

### Processo de contribuição para a especificação

O [guia oficial de contribuição](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
exige provas concretas de implementação e encaminha as propostas através do processo de
[Proposta de melhoria da especificação (SEP) processo](https://modelcontextprotocol.io/community/sep-guidelines).
Discuta uma proposta com o grupo de trabalho relevante antes de a redigir e
obtenha um patrocinador antes de assinalar um pull request de SEP como pronto para revisão.

À data verificada, apenas os membros da `modelcontextprotocol` organização do GitHub
podem abrir pull requests para o repositório da especificação.
Quem não for membro deve utilizar os modelos de issue ou os grupos de trabalho do repositório para que uma alteração
seja considerada. Esta restrição não se aplica de forma geral aos SDKs nem aos repositórios de
servidores independentes; consulte os respetivos guias.

### Configurar o repositório de destino

Para trabalhar na especificação, siga as
[instruções de configuração](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
atuais. Utilize a `.nvmrc` (versão do Node) e as versões das dependências do ficheiro de bloqueio (indicadas no repositório), não os
requisitos de execução de um SDK não relacionado. Os nomes dos scripts abaixo foram verificados na
[`package.json` versão `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Tarefa | Script do repositório original |
| --- | --- |
| Validar o código-fonte do esquema TypeScript | `npm run check:schema:ts` |
| Gerar novamente os artefactos do esquema | `npm run generate:schema` |
| Verificar a documentação | `npm run check:docs` |
| Formatar o código-fonte e a documentação | `npm run format` |
| Pré-visualizar a documentação | `npm run serve:docs` |

O exercício local de CSV não executa estes comandos do repositório original. Alguns requerem uma
shell compatível com POSIX, como o Bash; consulte o guia original para obter instruções para o seu
ambiente. Não edite manualmente os artefactos de esquema gerados.

## Exercício de contribuição: um servidor CSV local

Uma ferramenta MCP é uma operação disponibilizada por um servidor, não uma subclasse de uma
«biblioteca padrão» definida pelo protocolo. Este exemplo, criado para o currículo, utiliza as
APIs do `MCPServer` oficial `@mcp.tool()` SDK de Python.

Abra o [exemplo executável e as instruções de configuração](samples/python/README.md).
O exercício é opcional: pode ler as orientações de contribuição e avançar
para o Módulo 07 sem instalar nada. A comunicação é feita através da entrada e da saída
padrão (stdio), um canal entre processos locais.
O código-fonte completo inclui:

- [Servidor](../../../06-CommunityContributions/samples/python/csv_server.py): resumir CSV, filtrar linhas por uma
  subcadeia literal ou converter linhas em registos compatíveis com JSON.
- [Cliente](../../../06-CommunityContributions/samples/python/client.py): iniciar o servidor através de stdio, enviar um pedido de
  descoberta, enumerar a ferramenta e testar cada operação.
- [Testes](../../../06-CommunityContributions/samples/python/test_csv_server.py): verificar o comportamento de CSV, os limites de
  entrada, os erros visíveis e os pedidos de protocolo reais.

O exercício aceita apenas texto CSV. Não obtém dados de URLs, não lê ficheiros locais,
não carrega modelos nem exige pandas. A entrada está limitada a 16 384 bytes de UTF-8,
(uma codificação de caracteres), 100 linhas de dados e 32 colunas. Rejeita
cabeçalhos duplicados ou vazios e linhas com larguras inconsistentes. Os valores CSV permanecem
cadeias de caracteres: a conversão não infere tipos
numéricos, não executa fórmulas nem modifica ficheiros.

### Contribuir com uma correção de erro

Imagine que um filtro CSV trata incorretamente o valor de pesquisa do utilizador como uma
expressão regular `.` . Nesse caso, um
ponto
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) corresponderia a quase todas as linhas. O exemplo
mostra o comportamento pretendido através de uma chamada real à ferramenta. Trata-se de um exercício curricular, não de uma afirmação
de que um SDK oficial contém esse erro.

Para contribuir para um projeto existente:

1. Reproduza o comportamento comunicado numa versão exata.
2. Adicione um teste de regressão específico que falhe antes da correção.
3. Faça a correção mais pequena possível e execute as verificações prescritas pelo projeto.
4. Descreva a causa, o comportamento esperado e os resultados observados no seu PR.

### Expandir a ferramenta

Escolha uma melhoria, como selecionar um subconjunto de colunas. Defina o contrato de
entrada/e de saída, mantenha os limites existentes, rejeite colunas desconhecidas
e adicione um teste real do cliente antes de alterar a implementação. Não devolva
uma mensagem de sucesso para uma operação que não foi implementada.

O servidor já implementa o resumo, a filtragem e a conversão. A operação de transformação
não é anunciada intencionalmente; adicioná-la é uma tarefa de extensão,
não uma funcionalidade inacabada escondida por trás de uma resposta de sucesso.

### Compreender o comportamento atual do protocolo

O `2026-07-28` MCP transmite a versão, a identidade e as capacidades em cada pedido;
não utiliza uma negociação inicial nem um ID de sessão MCP. Consulte
[o controlo de versões e a compatibilidade](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

O cliente de exemplo envia um pedido `server/discover` para perguntar ao servidor que
versões de protocolo e capacidades suporta. Valida a resposta e seleciona a
revisão de destino. Caso contrário, o cliente Python fixado pode utilizar um resultado de
descoberta criado localmente; por isso, o pedido explícito verifica o servidor real. Em seguida,
enumera a ferramenta e faz chamadas reais através de stdio.

O SDK gera e valida o esquema de entrada da ferramenta (uma descrição dos
argumentos aceites) a partir da assinatura da função anotada. A validação da aplicação
continua a impor os limites de bytes UTF-8 e de linhas.
CSV inválido devolve um resultado de ferramenta com erro, não dados inventados nem uma resposta
vazia de sucesso. Os testes também verificam a rejeição de uma revisão de protocolo não suportada.

## Criar e partilhar servidores MCP

### Utilize um SDK oficial

A [descrição geral dos SDKs](https://modelcontextprotocol.io/docs/sdk) apresenta ligações para implementações de linguagens
e os respetivos níveis de suporte. Para outra linguagem, comece pelos exemplos atuais
e pelos manifestos dos pacotes, em vez de traduzir nomes de classes Python para APIs
inventadas.

O exemplo executável deste módulo está escrito em Python. Para outra linguagem, siga o guia de
contribuição do respetivo SDK e verifique a versão escolhida antes de publicar.

### Partilhar código e instruções de instalação

Partilhe um repositório de servidor com uma licença, dependências fixadas, código-fonte
executável, testes e um README. Documente o transporte, as revisões de protocolo
suportadas, os esquemas de entrada e/saída, os casos de erro, as permissões e os limites de recursos.
Distinga um processo stdio local de um serviço remoto.

Se distribuir um pacote Python, siga o
[Guia do utilizador de empacotamento de Python](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Utilize o `pyproject.toml` fluxo de trabalho atual e teste a instalação do
artefacto compilado num ambiente limpo. Não presuma que importar um pacote fictício
`mcp_tools` com o nome `mcp_server` implementa o SDK MCP. A dependência do SDK oficial
utilizada aqui é `mcp`.

Este exercício não publica um pacote, não submete uma entrada no registo nem implementa
um serviço remoto. A publicação exige uma identidade de pacote, credenciais
e revisão de lançamento próprias. Nunca inclua credenciais no código-fonte nem nos registos.

### Utilize o MCP Registry existente

O [MCP Registry oficial](https://modelcontextprotocol.io/registry/about)
já permite descobrir metadados de servidores. Aponta para pacotes ou servidores
remotos; não é um alojamento de pacotes nem um registo de chamadas de ferramentas individuais.
Está atualmente documentado como uma pré-visualização; por isso, consulte o esquema atual e o
[guia de publicação](https://modelcontextprotocol.io/registry/quickstart)
antes de submeter metadados.

Num projeto comunitário, considere melhorar a documentação ou criar um
diretório só de leitura com base na API documentada. Não confunda uma demonstração CRUD em memória
com um registo de produção. A publicação e a eliminação exigem verificação de identidade,
autorização, armazenamento persistente, controlos contra abusos e um
responsável operacional. Uma entrada no registo não substitui a análise do servidor.

### Laboratório: descobrir não é o mesmo que confiar

[Descobrir não é o mesmo que confiar](discover-vs-trust/README.md) (45–60 min,
mais um exercício eletivo opcional de 15 minutos) compara uma entrada no Registry, um Server
Card, `server/discover`e um evento. Valida-se um objeto local `tools/list`com um esquema fixado e os metadados do respetivo pacote, fixam-se definições de ferramentas para que uma `server.json`
descrição alterada exija uma nova aprovação e mantém-se a descoberta separada da
permissão. A
comparação das [extensões](discover-vs-trust/extensions-comparison.md)
identifica Skills, Server Cards e Events com a respetiva fase do ciclo de vida publicada.
Não é publicado nada num registo real.

## Colaboração e boas práticas de partilha

Mantenha os pull requests específicos e responda às revisões de forma construtiva. Uma boa
revisão verifica:

- **Clareza:** outro colaborador consegue instalar e compreender o exemplo?
- **Correção:** os testes abrangem o comportamento real do protocolo e os casos de erro?
- **Compatibilidade:** o SDK, o ambiente de execução e a revisão do protocolo estão explícitos?
- **Permissões:** o acesso aos dados, as chamadas externas e os efeitos secundários são claros?
- **Completude:** as dependências, as limitações e os comandos estão documentados?

Comunique problemas de segurança em privado, seguindo a política de segurança do projeto de destino.
Não inclua detalhes não divulgados, tokens, dados CSV privados nem registos sensíveis de
reprodução numa issue ou num PR público.

## Principais conclusões

- Escolha o repositório adequado e siga o respetivo processo de contribuição atual.
- Utilize as APIs dos SDKs oficiais e identifique com honestidade os exemplos curriculares.
- Teste operações bem-sucedidas e falhas através do transporte real.
- Partilhe provas reproduzíveis, não alegações de que exemplos não executados funcionam.
- Distinga a distribuição de pacotes, a descoberta de servidores e a invocação de ferramentas.

## Verifique a sua compreensão

1. Um servidor devolve linhas incorretas para um filtro literal. Onde comunicaria
   o problema e que evidências ajudariam um responsável pela manutenção a reproduzi-lo?
2. Porque é que uma entrada num registo não prova que é seguro executar um servidor?
3. Porque é que o exemplo pede explicitamente `server/discover`?

<details>
<summary>Respostas sugeridas</summary>

1. Use o sistema de acompanhamento de problemas desse servidor e inclua a respetiva versão, um
   exemplo de entrada não sensível, o resultado esperado, o resultado obtido e os passos para reproduzir o problema.
2. Uma entrada descreve um servidor; não valida de forma independente o respetivo código,
   permissões, manutenção ou compatibilidade.
3. O pedido verifica as versões e capacidades anunciadas pelo servidor real,
   em vez de depender do resultado de descoberta criado localmente pelo cliente.

</details>

Para praticar, execute o [exercício opcional de CSV](samples/python/README.md), e depois
experimente a melhoria em [Alargar a ferramenta](#extend-the-tool). Se partilhar uma
alteração, siga a política de contribuições do projeto de destino.

## Recursos adicionais

- [SDK de Python `v2.3.0` código-fonte](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Guia de contribuições do SDK de Python](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [Projetos da comunidade MCP](https://github.com/topics/model-context-protocol)

## O que se segue

Anterior: [Tópicos avançados](../05-AdvancedTopics/README.md) |
Prática opcional: [Exemplo de CSV local](samples/python/README.md) |
Seguinte: [Lições da adoção inicial](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->