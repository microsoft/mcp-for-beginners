# Implementação prática

[![Criar, testar e implementar aplicações MCP](../../../translated_images/pt-PT/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Use o código-fonte versionado abaixo quando o vídeo apresentar sintaxe antiga do SDK.

Este capítulo transforma conceitos do MCP em ferramentas, recursos, prompts e
clientes funcionais. Comece com um exemplo local, teste o comportamento do protocolo e, em seguida,
considere os controlos adicionais necessários para uma implementação remota.

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermédio. **Tempo de prática estimado:** 60–120 minutos,
sem contar a configuração, as transferências e o aprovisionamento na cloud.

## Antes de começar

Conclua primeiro as lições de [testes](../03-GettingStarted/08-testing/README.md) e
[implementação](../03-GettingStarted/09-deployment/README.md) .
Deverá conseguir executar um servidor local, usar um cliente para chamar uma ferramenta e
explicar por que motivo o acesso remoto requer autenticação e autorização. Escolha
uma linguagem que consiga ler; não precisa de instalar todos os ambientes de execução.

Um **SDK** (kit de desenvolvimento de software) é um conjunto de bibliotecas para criar
software. **stdio** (entrada/e saída padrão) permite que um cliente troque mensagens
com um processo que inicia. Uma **cache** armazena um resultado para possível reutilização; os
metadados da cache indicam a um cliente se pode reutilizar o resultado e durante quanto tempo. Um
**gateway** situa-se entre um cliente e um servidor e pode verificar ou encaminhar pedidos
de rede.

## Objetivos de aprendizagem

No final desta lição, será capaz de:

- Implementar funcionalidades MCP com um SDK oficial.
- Depurar e testar interações reais entre cliente e servidor.
- Criar ferramentas, recursos e prompts reutilizáveis.
- Conceber um fluxo de trabalho que combine várias ferramentas.
- Explicar a paginação, o tratamento de falhas e os limites da implementação remota.

## Prática: escolha um exemplo

1. Selecione uma linha e siga as instruções de configuração e teste. Python é um
   bom ponto de partida se quiser ver um servidor e um cliente em conjunto.
2. Localize uma ferramenta registada e acompanhe os respetivos argumentos na chamada do cliente
   e no resultado. Em seguida, procure um recurso ou prompt, caso o exemplo disponibilize algum.
3. Execute um teste com uma entrada inválida nos testes do exemplo. Identifique se a
   falha é um erro de validação, um erro da ferramenta ou um problema de ligação.
4. Regresse aqui para o exercício e para o teste de conhecimentos abaixo.

Os ficheiros README dos exemplos usam comandos do PowerShell; execute-os nas
diretorias indicadas. A configuração e as dependências variam consoante a linguagem.

| Exemplo | SDK de destino | Ambiente de execução de destino | Foco |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | SDK .NET `10.0.404` | Servidor HTTP e orquestração local do Aspire |
| [Java](samples/java/containerapp/README.md) | SDK Java `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Integração com Spring e limites dos fornecedores |
| [JavaScript](samples/javascript/README.md) | Servidor modular/cliente `2.4.0` | Node.js `26.14.0` | Ferramenta de conclusão, modelo de recurso, eventos |
| [TypeScript](samples/typescript/README.md) | Servidor modular/cliente `2.4.0` | Node.js `26.14.0` | Equivalente tipado e testes partilhados do protocolo |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Ferramentas, recursos, prompts, cliente completo |
| [Paginação](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Páginas de catálogo limitadas e cursores validados |
| [Caching](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` e `cacheScope` sugestões, modos de cache, armazenamentos partilhados |

Estes são alvos de validação, não uma garantia de que todos os anfitriões ou
serviços externos suportem esta revisão. As versões dos SDK e as revisões do protocolo são
números de versão diferentes. Siga as instruções de configuração e os dados de cada exemplo.

As ferramentas de conclusão de Node e Python usam `demo-model` e respostas simuladas.
Não contactam um fornecedor nem demonstram a qualidade, latência ou utilização de tokens
de um modelo real. Os testes simulam os limites dos fornecedores, quando aplicável; as chamadas à cloud
em tempo real são verificações separadas.

Referências oficiais:

- [Descrição geral dos SDK](https://modelcontextprotocol.io/docs/sdk)
- [SDK# de C](https://github.com/modelcontextprotocol/csharp-sdk)
- [SDK Java](https://github.com/modelcontextprotocol/java-sdk)
- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk)
- [Especificação atual](https://modelcontextprotocol.io/specification/2026-07-28/)

## Implementar as primitivas do servidor

**Os recursos** expõem contexto através de URIs. Liste recursos ou modelos de recurso,
e, em seguida, leia um URI específico. O exemplo de Python expõe `models://` e um
`greeting://{name}` modelo. O acesso aos recursos continua a precisar de autorização quando
os dados não são públicos.

**Os prompts** fornecem mensagens reutilizáveis que uma aplicação pode apresentar a um
modelo. O `review_code` prompt de Python insere o código fornecido num pedido de revisão;
não executa o código nem faz a revisão propriamente dita.

**As ferramentas** expõem operações invocáveis com esquemas de entrada. Um modelo pode propor uma
chamada, mas o anfitrião controla a execução, a aprovação do utilizador e o acesso. Valide
os argumentos, autorize a operação pedida e devolva um erro visível em caso de
falha. A validação do esquema, por si só, não autoriza uma ação.

Leia o código-fonte associado em vez de copiar fragmentos antigos de `.tool(...)`, inicialização,
ou chamadas de retorno do servidor para o cliente. Os exemplos de Node usam o registo modular do SDK
e o ponto de entrada moderno `serveStdio` . O cliente de Python fixa
a revisão e envia explicitamente a descoberta, evitando a cache de descoberta sintética
fixada do SDK.

## Testar o comportamento do protocolo

O protocolo moderno não usa `initialize`,
`notifications/initialized`, nem `Mcp-Session-Id`. Cada pedido inclui a sua
versão e os metadados do cliente. Os servidores implementam `server/discover`, devolvem
metadados do servidor e rejeitam revisões não suportadas.

Os testes iniciam clientes e servidores reais. Alguns trocam mensagens entre
processos através de stdio; outros enviam pedidos HTTP para um endereço de loopback, que
permanece na sua própria máquina. Alguns testes também inspecionam as mensagens originais,
incluindo o tipo de resultado e os metadados da cache, e não apenas a apresentação formatada do Inspector.
Os testes da

suite partilhada de Node instalam ambas as variantes da linguagem, compilam TypeScript
e são executados uma vez a partir de JavaScript. A suite de Python também inicia os programas de paginação
e caching. Siga os ficheiros README para obter os comandos exatos.

Mantenha os registos fora de stdout nos servidores stdio. Diagnostique uma falha antes de repetir;
repetir uma escrita sem uma chave de operação da aplicação e reconciliação pode
repetir o seu efeito secundário. Uma chave de operação é um identificador que a aplicação
usa para reconhecer novas tentativas da mesma escrita; para que essa proteção funcione, o servidor tem de a verificar e registar.
Reconciliação significa verificar se a escrita já produziu efeito antes de decidir o que fazer a seguir. Para
listagens maiores, consulte o
exercício de [paginação](pagination/README.md).

## Configuração do Inspector CLI

O Inspector é uma ferramenta opcional para enviar pedidos a um servidor MCP; os
testes de exemplo não precisam dele. Siga as instruções de [compilação a partir do código-fonte](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
para compilar o Inspector `2.18.0`, e depois defina o caminho da CLI no PowerShell:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Regresse à diretoria do exemplo escolhido e execute os comandos da CLI nele documentados.
Especifique sempre `--protocol-era modern`: os comandos ad hoc usam, caso contrário, o valor predefinido
legacy. `--connect-timeout 15000` é indicado em milissegundos. Use uma única opção variádica
`--tool-arg` para vários `key=value` argumentos.

Isto compila a CLI, não a aplicação Web interativa. Use apenas
dados de exemplo não sensíveis e reveja as dependências antes de usar dados privados.

## Proteger uma implementação remota

Os exemplos locais com stdio dependem do início de processos fidedignos. Colocar um deles atrás de um
serviço de escuta de rede não acrescenta automaticamente autenticação nem autorização.
Para Streamable HTTP, cada pedido precisa de `Mcp-Method` correspondente e, quando
necessário, de `Mcp-Name` cabeçalhos. Um gateway tem de preservar o corpo e os metadados necessários,
validar ou encaminhar o desafio de autenticação adequado e
não voltar a introduzir o ID de sessão removido nem o fluxo `/sse` legacy.

O Azure API Management é um exemplo de gateway. Pode aplicar políticas e
limitar as taxas de pedidos, mas o servidor continua a ter de verificar se um token foi emitido
para ele e se o autor da chamada pode executar a operação pedida. Não encaminhe diretamente para um serviço a jusante
um token destinado a outro recurso.
Remova as credenciais e os corpos de pedidos sensíveis dos registos.

Faça este exercício de implementação depois de o exemplo local passar nos testes:

1. Selecione o exemplo HTTP e documente a porta, o ponto final e o ambiente de execução reais.
2. Empacote o código-fonte atual, não um modelo externo antigo que se suponha ser
   compatível com o protocolo. Mantenha os segredos no armazenamento de segredos da plataforma.
3. Configure HTTPS e autorização antes de abrir o acesso público. Verifique se
   o token se destina a este servidor e concede apenas as permissões de que
   o autor da chamada precisa.
4. Configure o tratamento dos/cabeçalhos dos pedidos no gateway e limites para os tamanhos dos pedidos,
   o tempo de execução e as taxas.
5. A partir de um cliente SDK real, verifique a descoberta e uma operação permitida através
   do gateway. Verifique também se a ausência de tokens, os públicos-alvo incorretos, as permissões insuficientes
   e cabeçalhos de nome de método/em conflito falham.
6. Teste a limpeza, a rotação de credenciais e a observabilidade sem registar
   tokens nem conteúdo privado em bruto.

Os exemplos locais não configuram uma implementação remota, um fornecedor de identidade
nem políticas de gateway. Verifique cada um separadamente antes de expor um serviço.
O aprovisionamento de recursos pode ter custos; use uma subscrição de teste e elimine os
recursos.

Consulte a [especificação de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
e as [lições de segurança](../02-Security/README.md) antes de implementar.

## Exercício

Conceba um fluxo de trabalho para um problema do seu domínio:

1. Identifique três ou quatro operações úteis e as permissões necessárias.
2. Desenhe as interações entre o anfitrião, o fornecedor de modelos, o cliente MCP e o servidor.
3. Implemente uma operação usando o padrão real do SDK de um exemplo executável.
4. Adicione um prompt que descreva como utilizar a operação sem conceder autoridade adicional.
5. Teste a execução com êxito, uma entrada inválida, uma recusa e um pedido repetido.
6. Decida que estado precisa de um identificador explícito, de um prazo de validade ou de uma chave de operação.

## Verifique os seus conhecimentos

1. Qual é a diferença entre uma ferramenta, um recurso e um prompt?
2. Porque é que a validação do esquema, por si só, não autoriza uma chamada de ferramenta?
3. O que deve um cliente fazer com um cursor de paginação?

**Verificação:** Uma ferramenta executa uma operação, um recurso fornece contexto e um
prompt fornece mensagens reutilizáveis. A autorização decide separadamente se
o autor da chamada pode executar a operação. Reenvie o cursor sem o alterar até
o servidor não devolver um cursor seguinte.

## Resumo e próximos passos

Acompanhou uma operação MCP local e considerou o que muda num limite de rede.
Continue com os exercícios opcionais específicos de [paginação](pagination/README.md) e
[caching](caching/README.md) e, em seguida, aplique o que
aprendeu em
[boas práticas](../08-BestPractices/README.md) e
[estudos de caso](../09-CaseStudy/README.md). Para uma vertente opcional mais aprofundada, consulte
[tópicos avançados](../05-AdvancedTopics/README.md).

**Lição anterior:** [Implementar servidores MCP](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->