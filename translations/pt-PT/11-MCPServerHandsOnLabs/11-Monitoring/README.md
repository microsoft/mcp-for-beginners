# Monitorização e observabilidade

Esta lição tem como alvo [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilize CPython **3.13.17**, **mcp 2.3.0**, e o Inspector opcional **2.18.0**.
Comece pela telemetria já emitida por
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) e [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Reserve 45–90 minutos, sem contar a configuração e o aprovisionamento. Conclua
[os testes](../08-Testing/README.md); o exercício opcional na cloud também necessita de
um recurso Azure Monitor aprovado e de um exportador configurado separadamente.

## Objetivos de aprendizagem

- Planear a integração do Application Insights.
- Conceber registos estruturados que respeitem a privacidade.
- Recolher métricas de desempenho relevantes.
- Configurar alertas acionáveis.
- Criar dashboards operacionais.
- Estabelecer procedimentos de resolução de incidentes.

## Observar o percurso local implementado

O wrapper da operação da ferramenta mede o tempo decorrido com um relógio monotónico e
regista um nome estável para a ferramenta, bem como a duração, em stderr. As falhas esperadas registam um tipo de
falha; os adaptadores do fornecedor da base de dados/removem os detalhes privados da resposta do
erro apresentado à ferramenta. O processo nunca escreve diagnósticos no canal stdout do MCP
.

`tool_finished` significa que a operação terminou, **não** que tenha sido bem-sucedida. Correlacione
com `tool_failed` o resultado da ferramenta; não use a contagem de eventos concluídos
como métrica de sucesso. Um exportador de produção deve registar um rótulo de resultado explícito e limitado, bem como a correlação do pedido, num único
evento e/span.

A ferramenta de relatórios também escreve uma contagem de linhas sanitizada (`sales_summary row_count=N`)
em stderr através do mesmo registador operacional. Não envia notificações de registo do protocolo,
uma vez que a capacidade de registo do MCP foi preterida em 2026-07-28.
Um pedido que forneça a `io.modelcontextprotocol/logLevel` chave de metadados
continua sem receber nenhuma, e nada altera o registo operacional ou estabelece um
estado de registo persistente.

Execute o teste do protocolo para observar esse comportamento. Este captura stderr do servidor
e verifica que stdout contém apenas JSON-RPC:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Estes são sinais operacionais, não um arquivo de eventos duradouro com garantias de auditoria, nem
uma prova independente de autorização. Nunca inclua valores SQL, prompts em bruto, vetores, tokens, DSNs, dados de clientes ou resultados sensíveis de ferramentas na telemetria.
na telemetria.

## Adicionar o Application Insights como exercício explícito

Um **exportador** envia telemetria de uma aplicação para um serviço de observabilidade.
O Application Insights é o serviço Azure utilizado neste exercício opcional.
Um **histograma** agrupa medições em intervalos, ajudando a mostrar a respetiva distribuição.

Num ambiente Azure aprovado, siga as
[orientações atuais do Azure Monitor OpenTelemetry para Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
Escolha e fixe uma distribuição do Azure Monitor compatível numa alteração de dependências separada e revista; depois, configure-a uma única vez no arranque do processo. Esta aplicação local
não instala um exportador para a cloud nem finge ter transmitido telemetria.
não instala um exportador para a cloud nem finge ter transmitido telemetria.

1. Identifique o recurso Application Insights aprovado e a política de acesso à/retenção
   . Forneça a configuração do exportador através de definições de processo protegidas.
1. Instrumente a entrada e a/saída da ferramenta, a aquisição de ligações do conjunto, a execução de SQL e as
   chamadas do fornecedor com spans/subordinados. Não registe instruções da base de dados nem corpos de pedidos
   que contenham valores sensíveis.
1. Associe os eventos locais de/resultado e duração a contadores e histogramas com rótulos limitados de
   ferramenta e/estado. Mantenha os identificadores da/loja e do/produto fora dos rótulos das métricas.
1. Verifique a propagação do contexto em pedidos concorrentes e no cancelamento; nenhum contexto de utilizador
   ou de inquilino deve permanecer associado a uma ligação ou tarefa reutilizada/.
1. Gere um sucesso sintético, uma loja cujo acesso foi negado, um tempo limite excedido e uma falha do fornecedor.
   Confirme a receção, a redação, a amostragem e o comportamento de descarga no/encerramento.

Este exercício exige que instale e configure um exportador e confirme
que o Application Insights recebe os eventos. Siga as APIs atuais do
SDK/do exportador instalado, em vez de copiar instrumentação especulativa.

## Escolher métricas que respondam a questões operacionais

| Questão | Sinal | Verificação antes de alertar |
| --- | --- | --- |
| Os utilizadores estão a obter relatórios? | Chamadas por ferramenta/resultado e taxa de erros | Contagem mínima de pedidos e telemetria em falta |
| A base de dados está saturada? | Espera no conjunto e duração dos comandos | Número de réplicas, limite máximo do conjunto e limite de ligações da base de dados |
| A pesquisa está a ficar mais lenta? | Latência do fornecedor/Respostas 429 e duração das consultas | Quota, dimensão do corpus de vetores e plano do índice |
| Está a ser sondada uma fronteira? | Loja com acesso negado/token/e eventos de origem | Correlação e falsos positivos sem expor segredos |
| Uma versão introduziu uma regressão? | Latência/e comparação de erros por revisão | Volume de pedidos, intervalo e dimensão da amostra semelhantes |

Um dashboard deve mostrar o volume de pedidos, os erros, os percentis de latência, a espera na base de dados,
a limitação de pedidos do fornecedor e a revisão da implementação. Distinga a ausência de atividade
da ausência de telemetria. Utilize valores de referência medidos e objetivos de nível de serviço,
não limiares percentuais inventados/de latência copiados de um exemplo.

## Criar um procedimento operacional acionável

Para cada alerta, registe o serviço afetado, a gravidade, o responsável, a consulta de triagem,
a mitigação segura, a via de escalamento e a verificação da recuperação.

Para erros elevados das ferramentas, compare os resultados das ferramentas com as falhas do conjunto e do/fornecedor.
Para respostas lentas, separe a aquisição de ligações do conjunto, o tempo da base de dados, o tempo de incorporação,
e o tempo do gateway do/anfitrião. Perante uma preocupação com o isolamento, restrinja o acesso através do processo
aprovado e preserve provas sanitizadas; nunca desative o RLS para restabelecer a
disponibilidade.

Uma falha do exportador não deve parecer silenciosamente uma ausência de atividade normal. Monitorize as falhas de
exportação e de/descarga de forma independente e defina uma política limitada de armazenamento temporário e de/descarte.
As credenciais de auditoria e monitorização devem ter o mínimo de privilégios e um período de retenção limitado.

## Exercício

Registe um relatório local bem-sucedido, uma loja cujo acesso foi negado e uma falha de dependência
sem registar argumentos privados. Elabore um dashboard e uma regra de alerta com base
nesses campos de evento. No exercício na cloud, observe os mesmos casos sintéticos
no recurso previsto.

Verifique se compreendeu: `tool_finished` inclui operações bem-sucedidas e falhadas
. Por si só, não pode servir como contador de sucessos.

## O que aprendeu

A telemetria é útil quando preserva os limites dos pedidos, a privacidade e o significado
dos resultados. [Anterior: implementação](../10-Deployment/README.md) |
[Seguinte: boas práticas](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->