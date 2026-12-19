# Melhores práticas e otimização

Esta lição tem como alvo [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, e o Inspector opcional **2.18.0**.
Conclua a [solução partilhada](../solution/README.md) antes do projeto final.
Reserve 45–90 minutos, excluindo a configuração e o aprovisionamento. Reveja os
laboratórios anteriores primeiro. As tarefas em tempo real de recuperação, base de dados, empacotamento e cloud exigem
as respetivas dependências opcionais.

## Objetivos de aprendizagem

- Aplique otimizações de desempenho com base em medições.
- Reforce os limites da aplicação, da identidade, da rede e da base de dados.
- Conceba padrões de implementação escaláveis.
- Estabeleça procedimentos de monitorização, manutenção e recuperação.
- Controle os custos sem ocultar falhas.
- Contribua com melhorias reproduzíveis para a comunidade MCP.

## Otimize com base em evidências

Mantenha intactos os limites das consultas nomeadas e dos tenants durante a otimização. Comece pelos
planos de consulta, tempos de espera do pool e latência do fornecedor num conjunto de dados conhecido. Preserve os resultados exatos e o isolamento dos tenants ao comparar uma alteração de índice, cache ou classificação.
Tenha em conta cada réplica, processo de ingestão, tarefa de manutenção e quota dos serviços a jusante.

Não desative as pesquisas sequenciais globalmente, não defina parâmetros privilegiados do servidor em
ligações normais do pool nem aumente os limites do pool com base apenas na contagem de CPUs.
Tenha em conta cada réplica, processo de ingestão, tarefa de manutenção e quota dos serviços a jusante.
Os timeouts e o cancelamento têm de reverter a transação e libertar as ligações.

O armazenamento em cache cria um novo limite de dados. Indexe os resultados pela identidade do tenant relevante para a autorização, pela versão da política, pelos argumentos da consulta e pela versão do modelo, conforme aplicável.
identidade/versão da política, argumentos da consulta e versão do modelo/da coleção, conforme aplicável.
Limite o tamanho e o tempo de vida da cache. A revogação e as atualizações dos dados exigem invalidação.
A aplicação didática evita intencionalmente uma cache de resultados/de embeddings global ao processo,
pelo que nenhuma cache oculta pode expor os resultados de um armazenamento a outro.

## Mantenha intacto o modelo de segurança

Reveja o [laboratório de segurança](../02-Security/README.md) antes de expor qualquer endpoint de rede.
Uma lista de verificação de produção inclui metadados OAuth atuais,/PKCE/indicadores de recurso
validação exata das respostas do emissor, verificações da audiência, ausência de passagem de tokens, proteção de
Host/Origin/e DNS, privilégio mínimo, SQL parametrizado,
chaves seguras por tenant e testes negativos reais de RLS.

Nenhum modelo/nem argumento de ferramenta concede acesso ao armazenamento. Um identificador de continuação tem de ser
explícito, associado ao chamador, limitado ao âmbito, expirar e ser revogável, com autorização
novamente verificada em cada utilização. Nunca transforme requestState, a descoberta ou uma definição da base de dados,
ou uma ligação persistente numa credencial de identidade.

Mantenha separadas as identidades de execução, ingestão, migração, cópia de segurança e implementação.
Rode as credenciais através do fluxo de trabalho aprovado pelo operador e verifique se as credenciais antigas
credenciais/já não funcionam. Não rode credenciais reais nem enfraqueça
as definições de segurança como parte do comando de teste predefinido de um tutorial.

## Planeie operações fiáveis

Promova artefactos imutáveis com a respetiva revisão de origem, resolução de dependências,
evidências dos testes executados e lacunas conhecidas. Volte a verificar o comportamento do protocolo após atualizações do SDK: descoberta, tipos de resultado obrigatórios, erros de versão, MRTR e metadados do pedido
são comportamento observável, não uma caixa de verificação da versão do pacote.
são comportamento observável, não uma caixa de verificação da versão do pacote.

Mantenha um procedimento de cópia de segurança e restauro testado,/um plano de failover, um artefacto de reversão,
um responsável de prevenção, uma política de retenção e uma política de novas tentativas limitada. Preveja orçamento para registos,
armazenamento da base de dados,/índices, embeddings, rede e capacidade inativa. Um erro do fornecedor
não é autorização para devolver embeddings inventados nem para alegar um resultado vazio
com sucesso.

A implementação na nuvem, a interoperabilidade com anfitriões e os objetivos de nível de serviço exigem
verificações no ambiente correspondente.

## Avaliação do projeto final

| Tarefa | Evidência de aceitação |
| --- | --- |
| Iniciar o cliente oficial | Descoberta atual e um relatório estruturado com os totais de sementes esperados |
| Demonstrar MRTR | Ciclo de perguntas sem operações na BD; aceitar e cancelar resultados |
| Rejeitar um armazenamento não autorizado | Sem chamada ao fornecedor/do repositório e com um erro explícito |
| Verificar a vinculação SQL/ao contexto | Testes de contrato offline e teste RLS real com um pool de uma ligação |
| Comparar a recuperação | Resultados semânticos autorizados/híbridos e um conjunto de relevância medido com embeddings reais |
| Ajustar uma consulta | Antes/e depois: planos, mesma correção, dados de latência realistas |
| Empacotar a aplicação | Conteúdo da imagem revisto, execução sem root, sem credenciais incorporadas |
| Conceber a implementação remota | Token testado/Origin/limite de tenant antes da exposição à entrada |
| Praticar operações | Resultado do restauro, critérios de reversão, responsável pelos alertas e telemetria expurgada |

Conclua cada verificação aplicável antes de considerar concluído o projeto final.
A aprovação apenas do conjunto de testes offline não demonstra o comportamento da base de dados em tempo real/nem o comportamento da cloud
ou a preparação para produção.

## Contribua de forma responsável

Abra alterações com uma reprodução mínima, revisão atual do SDK,/revisão da especificação, explícitos
comandos de teste e a origem de cada exemplo. Use o repositório
[guia de contribuição](../../CONTRIBUTING.md) e a
[política de segurança](../../SECURITY.md) para o canal de comunicação adequado.

Para continuar, acrescente um relatório empresarial de âmbito limitado ou avalie uma estratégia de
recuperação diferente. Não amplie o servidor para aceitar SQL arbitrário só para tornar
a demonstração mais flexível.

## O que aprendeu

O percurso completo combina os mecanismos MCP atuais, autoridade explícita, um modelo de
base de dados coerente, adaptadores de recuperação reais e operações baseadas em evidências.
[Anterior: monitorização](../11-Monitoring/README.md) |
[Seguinte: módulo 12.](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->