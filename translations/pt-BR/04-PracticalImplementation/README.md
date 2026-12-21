# Implementação prática

[![Criar, testar e implantar aplicações MCP](../../../translated_images/pt-BR/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Use o código-fonte versionado abaixo quando o vídeo mostrar a sintaxe antiga do SDK.

Este capítulo transforma conceitos de MCP em ferramentas, recursos, prompts e
clientes funcionais. Comece com um exemplo local, teste o comportamento do protocolo e, em seguida,
considere os controles adicionais necessários para uma implantação remota.

Esta aula tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermediário. **Tempo estimado de prática:** 60–120 minutos,
sem contar a configuração, os downloads e o provisionamento na nuvem.

## Antes de começar

Conclua primeiro as aulas de [testes](../03-GettingStarted/08-testing/README.md) e
[implantação](../03-GettingStarted/09-deployment/README.md) .
Você deve saber executar um servidor local, usar um cliente para chamar uma ferramenta e
explicar por que o acesso remoto exige autenticação e autorização. Escolha
uma linguagem que consiga ler; não é necessário instalar todos os ambientes de execução.

Um **SDK** (kit de desenvolvimento de software) é um conjunto de bibliotecas para criar
software. **stdio** (entrada padrão/saída) permite que um cliente troque mensagens
com um processo que ele inicia. Um **cache** armazena um resultado para possível reutilização; os metadados do
cache informam ao cliente se ele pode reutilizá-lo e por quanto tempo. Um
**gateway** fica entre um cliente e um servidor e pode verificar ou encaminhar solicitações
de rede.

## Objetivos de aprendizagem

Ao final desta aula, você será capaz de:

- Implementar recursos MCP com um SDK oficial.
- Depurar e testar interações reais entre cliente e servidor.
- Criar ferramentas, recursos e prompts reutilizáveis.
- Projetar um fluxo de trabalho que combine várias ferramentas.
- Explicar paginação, tratamento de falhas e limites da implantação remota.

## Prática: escolha um exemplo

1. Selecione uma linha e siga as instruções de configuração e teste. Python é um
   bom ponto de partida se você quiser ver um servidor e um cliente juntos.
2. Localize uma ferramenta registrada e acompanhe suas entradas na chamada do cliente
   e no resultado. Em seguida, encontre um recurso ou prompt, se esse exemplo disponibilizar um.
3. Execute uma verificação de entrada inválida nos testes do exemplo. Identifique se a
   falha é um erro de validação, um erro da ferramenta ou um problema de conexão.
4. Volte aqui para fazer o exercício e responder à verificação de conhecimentos abaixo.

Os READMEs dos exemplos usam comandos do PowerShell; execute-os nos diretórios
indicados. A configuração e as dependências variam conforme a linguagem.

| Exemplo | SDK alvo | Ambiente de execução alvo | Foco |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | SDK do .NET `10.0.404` | Servidor HTTP e orquestração local com Aspire |
| [Java](samples/java/containerapp/README.md) | SDK do Java `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Integração com Spring e limites do provedor |
| [JavaScript](samples/javascript/README.md) | Servidor modular/cliente `2.4.0` | Node.js `26.14.0` | Ferramenta de conclusão, modelo de recurso, eventos |
| [TypeScript](samples/typescript/README.md) | Servidor modular/cliente `2.4.0` | Node.js `26.14.0` | Contraparte tipada e testes compartilhados do protocolo |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Ferramentas, recursos, prompts e cliente completo |
| [Paginação](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Páginas de catálogo limitadas e cursores validados |
| [Cache](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` e `cacheScope` dicas, modos de cache e armazenamentos compartilhados |

Estes são alvos de validação, não uma promessa de que todos os hosts ou
serviços externos dão suporte a esta revisão. As versões dos SDKs e as revisões do protocolo são
números de versão diferentes. Siga as instruções de configuração e as evidências de cada exemplo.

As ferramentas de conclusão de Node e Python usam `demo-model` e respostas simuladas.
Elas não chamam um provedor nem comprovam a qualidade, a latência ou o uso de tokens
de modelos reais. Quando aplicável, os testes injetam limites do provedor; chamadas em nuvem
reais são verificações separadas.

Referências oficiais:

- [Visão geral dos SDKs](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [SDK do Java](https://github.com/modelcontextprotocol/java-sdk)
- [SDK do TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)
- [SDK do Python](https://github.com/modelcontextprotocol/python-sdk)
- [Especificação atual](https://modelcontextprotocol.io/specification/2026-07-28/)

## Implementar as primitivas do servidor

**Recursos** expõem contexto por meio de URIs. Liste recursos ou modelos de recursos,
e, em seguida, leia uma URI específica. O exemplo em Python expõe `models://` e um
`greeting://{name}` modelo. O acesso aos recursos ainda exige autorização quando
os dados não são públicos.

**Prompts** fornecem mensagens reutilizáveis que uma aplicação pode apresentar a um
modelo. O `review_code` prompt do Python insere o código fornecido em uma solicitação de
revisão; ele não executa o código nem faz a revisão por conta própria.

**Ferramentas** expõem operações invocáveis com esquemas de entrada. Um modelo pode propor uma
chamada, mas o host controla a execução, a aprovação do usuário e o acesso. Valide
os argumentos, autorize a operação solicitada e retorne um erro visível em caso de
falha. A validação do esquema, por si só, não autoriza uma ação.

Leia o código-fonte vinculado em vez de copiar fragmentos antigos de `.tool(...)`, inicialização,
ou chamadas de retorno do servidor para o cliente. Os exemplos de Node usam o registro modular do SDK
e o ponto de entrada moderno `serveStdio` . O cliente Python fixa
a revisão e envia explicitamente a descoberta, evitando o cache sintético de descoberta fixada do SDK.
do SDK.

## Testar o comportamento do protocolo

O protocolo moderno não usa `initialize`,
`notifications/initialized`, nem `Mcp-Session-Id`. Cada solicitação inclui seus
metadados de versão e do cliente. Os servidores implementam `server/discover`, retornam
metadados do servidor e rejeitam revisões sem suporte.

Os testes iniciam clientes e servidores reais. Alguns trocam mensagens entre
processos por stdio; outros enviam solicitações HTTP para um endereço de loopback, que
permanece na sua própria máquina. Alguns testes também inspecionam as mensagens originais,
incluindo o tipo de resultado e os metadados do cache, em vez de verificar apenas a exibição formatada do
Inspector.

O conjunto de testes compartilhado de Node instala as duas variantes de linguagem, compila o TypeScript
e é executado uma vez a partir do JavaScript. O conjunto de testes do Python também inicia os programas de paginação
e cache. Siga os READMEs para ver os comandos exatos.

Mantenha os logs fora do stdout nos servidores stdio. Diagnostique uma falha antes de tentar novamente;
repetir uma gravação sem uma chave de operação da aplicação e sem reconciliação pode
repetir seu efeito colateral. Uma chave de operação é um identificador que a aplicação
usa para reconhecer novas tentativas da mesma gravação; para essa proteção funcionar, o servidor precisa verificá-la e registrá-la.
Reconciliação significa verificar se a gravação já teve efeito antes de decidir o que fazer em seguida. Para
listagens maiores, siga o
exercício de [paginação](pagination/README.md).

## Configuração da CLI do Inspector

O Inspector é uma ferramenta opcional para enviar solicitações a um servidor MCP; os
testes de exemplo não exigem seu uso. Siga as [instruções para compilar a partir do código-fonte](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
para compilar o Inspector `2.18.0`, e depois defina o caminho da CLI no PowerShell:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Volte ao diretório do exemplo escolhido e execute os comandos da CLI documentados.
Sempre especifique `--protocol-era modern`: caso contrário, os comandos ad hoc usam por padrão a versão
legada. `--connect-timeout 15000` usa milissegundos. Use uma única opção variádica
`--tool-arg` para vários `key=value` argumentos.

Isso compila a CLI, não a aplicação web interativa. Use apenas
dados de exemplo não confidenciais e revise as dependências antes de usar dados privados.

## Proteger uma implantação remota

Os exemplos locais com stdio dependem da inicialização de processos confiáveis. Colocar um deles atrás de um
listener de rede não adiciona automaticamente autenticação ou autorização.
Para Streamable HTTP, cada solicitação precisa de um `Mcp-Method` correspondente e, quando
necessário, de `Mcp-Name` cabeçalhos. Um gateway deve preservar o corpo e os
metadados necessários, validar ou encaminhar o desafio de autenticação apropriado e
não reintroduzir o ID de sessão removido nem o fluxo `/sse` legado.

O Azure API Management é um exemplo de gateway. Ele pode aplicar políticas e
limitar as taxas de solicitações, mas o servidor ainda precisa verificar se um token foi emitido
para ele e se o chamador pode executar a operação solicitada. Não encaminhe diretamente para um serviço downstream um
token destinado a outro recurso.
Remova credenciais e corpos de solicitações confidenciais dos logs.

Faça este exercício de implantação depois que o exemplo local passar nos testes:

1. Selecione o exemplo HTTP e documente a porta, o endpoint e o ambiente de execução reais.
2. Empacote o código-fonte atual, não um modelo externo legado presumido como compatível com o
   protocolo. Mantenha os segredos no repositório de segredos da plataforma.
3. Configure HTTPS e autorização antes de abrir o acesso público. Verifique se
   o token é destinado a este servidor e concede apenas as permissões de que o
   chamador precisa.
4. Configure o tratamento de cabeçalhos das solicitações do gateway e limites/para o tamanho das solicitações,
   o tempo de execução e as taxas.
5. Com um cliente SDK real, verifique a descoberta e uma operação permitida por meio
   do gateway. Verifique também se tokens ausentes, públicos-alvo incorretos, permissões insuficientes
   e cabeçalhos conflitantes de nome do método/causam falha.
6. Teste a limpeza, a rotação de credenciais e a observabilidade sem registrar
   tokens nem conteúdo privado bruto.

Os exemplos locais não configuram uma implantação remota, um provedor de identidade
nem uma política de gateway. Verifique cada um separadamente antes de expor um serviço.
O provisionamento de recursos pode gerar custos; use uma assinatura de teste e limpe os
recursos.

Consulte a [especificação de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
e as [aulas de segurança](../02-Security/README.md) antes de implantar.

## Exercício

Projete um fluxo de trabalho para um problema do seu domínio:

1. Identifique três ou quatro operações úteis e as permissões necessárias.
2. Desenhe como o host, o provedor do modelo, o cliente MCP e o servidor interagem.
3. Implemente uma operação usando o padrão de SDK real de um exemplo executável.
4. Adicione um prompt que descreva como usá-la sem conceder autoridade extra.
5. Teste a execução bem-sucedida, uma entrada inválida, uma negação e uma solicitação repetida.
6. Decida qual estado precisa de um identificador explícito, prazo de expiração ou chave de operação.

## Verifique sua compreensão

1. Qual é a diferença entre uma ferramenta, um recurso e um prompt?
2. Por que a validação do esquema, por si só, não autoriza uma chamada de ferramenta?
3. O que um cliente precisa fazer com um cursor de paginação?

**Verificação:** Uma ferramenta executa uma operação, um recurso fornece contexto e um
prompt fornece mensagens reutilizáveis. A autorização decide separadamente se
o chamador pode executar a operação. Envie o cursor de volta sem alterá-lo até
que o servidor não retorne um próximo cursor.

## Resumo e próximos passos

Você acompanhou uma operação MCP local e considerou o que muda em um limite de
rede. Continue com os exercícios opcionais específicos de [paginação](pagination/README.md) e
[cache](caching/README.md) e depois aplique o que
aprendeu em
[boas práticas](../08-BestPractices/README.md) e
[estudos de caso](../09-CaseStudy/README.md). Para um aprofundamento opcional, consulte
[tópicos avançados](../05-AdvancedTopics/README.md).

**Aula anterior:** [Implantando servidores MCP](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->