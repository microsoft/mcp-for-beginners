# Práticas recomendadas e otimização

Esta lição tem como alvo [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, e o Inspector opcional **2.18.0**.
Conclua a [solução compartilhada](../solution/README.md) antes do projeto final.
Reserve de 45 a 90 minutos, sem contar a configuração e o provisionamento. Revise os
laboratórios anteriores primeiro. As tarefas ao vivo de recuperação, banco de dados, empacotamento e nuvem exigem
as respectivas dependências opcionais.

## Objetivos de aprendizagem

- Aplique otimizações de desempenho com base em medições.
- Reforce os limites da aplicação, da identidade, da rede e do banco de dados.
- Projete padrões de implantação escaláveis.
- Estabeleça procedimentos de monitoramento, manutenção e recuperação.
- Controle os custos sem ocultar falhas.
- Contribua com melhorias reproduzíveis para a comunidade MCP.

## Otimize com base em evidências

Mantenha intactos os limites de consultas nomeadas e de locatário durante os ajustes. Comece pelos
planos de consulta, pelo tempo de espera do pool e pela latência do provedor em um conjunto de dados conhecido. Preserve resultados exatos
e o isolamento entre locatários ao comparar uma alteração de índice, cache ou classificação.

Não desative verificações sequenciais globalmente, não defina configurações privilegiadas do servidor em
empréstimos comuns do pool nem aumente os limites do pool com base apenas na quantidade de CPUs. Considere
cada réplica, processo de ingestão, tarefa de manutenção e cota de sistemas downstream.
Os tempos limite e o cancelamento devem reverter a transação e liberar as conexões.

O armazenamento em cache cria um novo limite de dados. Use como chave dos resultados o locatário, a identidade
identidade/a versão da política, os argumentos da consulta e a versão do modelo/do corpus, conforme aplicável.
Limite o tamanho e o tempo de vida do cache. A revogação e as atualizações de dados exigem invalidação.
O aplicativo didático evita intencionalmente um cache de resultados/e embeddings global ao processo,
para que nenhum cache oculto possa vazar os resultados de um armazenamento para outro.

## Mantenha intacto o modelo de segurança

Revise o [laboratório de segurança](../02-Security/README.md) antes de expor qualquer endpoint de rede
. Uma lista de verificação de produção inclui metadados OAuth atuais/PKCE/de recurso
indicadores, validação exata da resposta do emissor, verificações de público-alvo, nenhuma passagem direta de token, proteção de Host
Host/Origin/e DNS, privilégio mínimo, SQL parametrizado,
chaves seguras para locatários e testes negativos reais de RLS.

Nenhum modelo/nem argumento de ferramenta concede acesso ao armazenamento. Um identificador de continuação deve ser
explícito, vinculado ao chamador, ter escopo definido, expirar e ser revogável, com a autorização
verificada novamente a cada uso. Nunca transforme requestState, descoberta, uma configuração do banco de dados
ou uma conexão persistente em uma credencial de identidade.

Mantenha separadas as identidades de execução, ingestão, migração, backup e implantação.
Alterne as credenciais usando o fluxo de trabalho aprovado para operadores e verifique se as antigas
credenciais/e identificadores já não funcionam. Não alterne credenciais reais nem enfraqueça
as configurações de segurança como parte do comando de teste padrão de um tutorial.

## Planeje operações confiáveis

Promova artefatos imutáveis junto com a revisão de origem, a resolução de dependências,
as evidências dos testes executados e as lacunas conhecidas. Verifique novamente o comportamento do protocolo após
atualizações do SDK: descoberta, tipos de resultado obrigatórios, erros de versão, MRTR e metadados de
solicitação são comportamentos observáveis, não apenas uma caixa a marcar para a versão do pacote.

Mantenha um runbook de backup e restauração/testado, um plano de failover e um artefato para reversão;
um responsável de plantão, uma política de retenção e uma política de novas tentativas com limites. Reserve orçamento para logs,
armazenamento do banco de dados,/índices, embeddings, rede e capacidade ociosa. Um erro do provedor
não é permissão para retornar embeddings inventados ou afirmar que um resultado vazio foi obtido
com sucesso.

A implantação na nuvem, a interoperabilidade com o host e os objetivos de nível de serviço exigem
verificações no ambiente correspondente.

## Avaliação do projeto final

| Tarefa | Evidência de aceitação |
| --- | --- |
| Iniciar o cliente oficial | Descoberta atual e um relatório estruturado com os totais esperados das sementes |
| Demonstrar MRTR | Rodada de perguntas sem operações no banco de dados; aceitar e cancelar resultados |
| Rejeitar um armazenamento não autorizado | Nenhuma chamada ao provedor/do repositório e um erro explícito |
| Verificar a vinculação SQL/de contexto | Testes de contrato offline e teste real de RLS com pool de uma conexão |
| Comparar a recuperação | Resultados semânticos autorizados/e híbridos, além de um conjunto de relevância medido usando embeddings reais |
| Ajustar uma consulta | Planos/antes e depois, mesma correção e dados de latência realistas |
| Empacotar o aplicativo | Conteúdo da imagem revisado, execução sem privilégios de root e sem credenciais incorporadas |
| Projetar a implantação remota | Token testado/Origin/e limite entre locatários testado antes da exposição à entrada de tráfego |
| Praticar as operações | Resultado da restauração, critérios de reversão, responsável pelos alertas e telemetria com dados confidenciais removidos |

Conclua cada verificação aplicável antes de considerar o projeto final concluído.
A aprovação apenas do conjunto de testes offline não comprova o comportamento do banco de dados ativo/nem da nuvem
nem a prontidão para produção.

## Contribua com responsabilidade

Abra alterações com uma reprodução mínima, a versão atual do SDK/e a revisão explícita da
especificação, os comandos de teste e a origem de cada exemplo. Use o
[guia de contribuição](../../CONTRIBUTING.md) e a
[política de segurança](../../SECURITY.md) do repositório para encontrar o canal de comunicação apropriado.

Para continuar, adicione um relatório de negócios com escopo limitado ou avalie uma estratégia diferente de
recuperação. Não amplie o servidor para aceitar SQL arbitrário só para tornar
a demonstração mais flexível.

## O que você aprendeu

O fluxo completo combina os mecanismos atuais do MCP, autoridade explícita, um modelo de banco de dados coerente,
adaptadores reais de recuperação e operações guiadas por evidências.
[Anterior: monitoramento](../11-Monitoring/README.md) |
[Próximo: módulo 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->