# Monitoramento e observabilidade

Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use o CPython **3.13.17**, **mcp 2.3.0**, e o Inspector opcional **2.18.0**.
Comece pela telemetria já emitida por
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) e [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Reserve de 45 a 90 minutos, sem contar a configuração e o provisionamento. Conclua
[os testes](../08-Testing/README.md); o exercício opcional na nuvem também requer
um recurso aprovado do Azure Monitor e um exportador configurado separadamente.

## Objetivos de aprendizagem

- Planejar a integração com o Application Insights.
- Projetar logs estruturados que respeitem a privacidade.
- Coletar métricas de desempenho significativas.
- Configurar alertas úteis.
- Criar painéis operacionais.
- Estabelecer procedimentos de resposta a incidentes.

## Observar o caminho local implementado

O wrapper da operação da ferramenta mede o tempo decorrido usando um relógio monotônico e
registra no stderr um nome estável para a ferramenta e a duração. Falhas esperadas registram um
tipo de falha; adaptadores de provedores de banco de dados/ocultam detalhes privados da resposta no
erro apresentado à ferramenta. O processo nunca imprime diagnósticos no canal stdout do MCP
.

`tool_finished` significa que a operação terminou, **não** que foi bem-sucedida. Correlacione
com `tool_failed` e o resultado da ferramenta; não use a contagem de eventos concluídos
como métrica de sucesso. Um exportador de produção deve registrar um rótulo de resultado explícito e limitado
e a correlação da solicitação em um único evento/span.

A ferramenta de relatório também grava uma contagem de linhas sanitizada (`sales_summary row_count=N`)
no stderr por meio do mesmo logger operacional. Ela não envia notificações de log do protocolo,
pois o recurso de registro em log do MCP foi preterido em 2026-07-28.
Uma solicitação que fornece a `io.modelcontextprotocol/logLevel` chave de metadados
ainda não recebe nada, e isso não altera o registro operacional nem estabelece
um estado de registro persistente.

Execute o teste de comunicação para observar esse comportamento. Ele captura o stderr do servidor
e verifica se o stdout contém apenas JSON-RPC:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Estes são sinais operacionais, não um repositório durável de eventos com qualidade de auditoria nem
uma prova independente de autorização. Nunca inclua valores SQL, prompts brutos,
vetores, tokens, DSNs, dados de clientes ou resultados confidenciais de ferramentas na telemetria.

## Adicione o Application Insights como exercício explícito

Um **exportador** envia telemetria de um aplicativo para um serviço de observabilidade.
O Application Insights é o serviço do Azure usado neste exercício opcional.
Um **histograma** agrupa medições em intervalos, ajudando a mostrar sua distribuição.

Para um ambiente Azure aprovado, siga as orientações atuais do
[Azure Monitor OpenTelemetry para Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
Escolha e fixe uma distribuição compatível do Azure Monitor em uma alteração de dependência separada e revisada
e configure-a uma única vez na inicialização do processo. Este aplicativo local
não instala um exportador de nuvem nem finge ter transmitido telemetria.

1. Identifique o recurso aprovado do Application Insights e a política de/acesso e retenção
   . Forneça a configuração do exportador por meio das configurações protegidas do processo.
1. Instrumente a entrada e a/saída da ferramenta, a aquisição de conexões do pool, a execução de SQL e as chamadas ao provedor
   com spans pai e/filho. Não registre instruções de banco de dados nem corpos de solicitações
   que contenham valores confidenciais.
1. Associe eventos locais de resultado e/duração a contadores e histogramas com rótulos limitados de
   ferramenta/e status. Mantenha os IDs de/loja e de/produto fora dos rótulos das métricas.
1. Verifique a propagação de contexto em solicitações simultâneas e em cancelamentos; nenhum contexto de usuário
   ou de locatário deve permanecer associado a uma conexão/reutilizada.
1. Gere casos sintéticos de sucesso, loja negada, tempo limite e falha do provedor.
   Confirme o recebimento, a redação, a amostragem e o comportamento de/encerramento após a descarga.

Este exercício exige que você instale e configure um exportador e confirme
que o Application Insights recebe os eventos. Siga as APIs atuais do
SDK/do exportador instalado, em vez de copiar uma instrumentação especulativa.

## Escolha métricas que respondam a perguntas operacionais

| Pergunta | Sinal | Verifique antes de gerar alertas |
| --- | --- | --- |
| Os usuários estão recebendo relatórios? | Chamadas por ferramenta,/resultado e taxa de erros | Contagem mínima de solicitações e telemetria ausente |
| O banco de dados está saturado? | Tempo de espera no pool e duração dos comandos | Contagem de réplicas, limite máximo do pool e limite de conexões do banco de dados |
| A busca está ficando lenta? | Latência do provedor/Respostas 429 e duração da consulta | Cota, tamanho do corpus vetorial e plano do índice |
| Uma fronteira está sendo sondada? | Eventos de loja/negados, tokens e/origens | Correlação e falsos positivos sem expor segredos |
| Uma versão causou regressão? | Latência e/comparação de erros por revisão | Composição semelhante das solicitações, intervalo de tempo e tamanho da amostra |

Um painel deve mostrar o volume de solicitações, os erros, os percentis de latência, a espera no
banco de dados, a limitação de taxa do provedor e a revisão da implantação. Diferencie atividade zero
de telemetria ausente. Use linhas de base medidas e objetivos de nível de serviço,
não limites percentuais de/latência inventados e copiados de um exemplo.

## Crie um procedimento de resposta acionável

Para cada alerta, registre o serviço afetado, a gravidade, o responsável, a consulta de triagem,
a mitigação segura, a rota de escalonamento e a verificação da recuperação.

Para erros elevados nas ferramentas, compare os resultados das ferramentas com as falhas do pool e do/provedor.
Para respostas lentas, diferencie a aquisição de conexões do pool, o tempo do banco de dados, o tempo de incorporação,
e o tempo do host/e do gateway. Para uma preocupação com isolamento, restrinja o acesso pelo processo
aprovado e preserve evidências sanitizadas; nunca desative o RLS para restaurar
a disponibilidade.

Uma falha do exportador não deve parecer silenciosamente uma ausência saudável de atividade. Monitore as falhas de
exportação e de/descarga de forma independente e defina uma política limitada de/descarte em buffer.
As credenciais de auditoria e monitoramento devem ter o menor privilégio necessário e retenção limitada.

## Exercício

Capture um relatório local bem-sucedido, uma loja negada e uma falha de dependência
sem registrar argumentos privados. Elabore um painel e uma regra de alerta com base
nesses campos de evento. No exercício na nuvem, observe os mesmos casos sintéticos
no recurso previsto.

Verifique sua compreensão: `tool_finished` inclui operações bem-sucedidas e malsucedidas
. Por si só, isso não pode servir como contador de sucessos.

## O que você aprendeu

A telemetria é útil quando preserva os limites das solicitações, a privacidade e o significado dos
resultados. [Anterior: implantação](../10-Deployment/README.md) |
[Próximo: práticas recomendadas](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->