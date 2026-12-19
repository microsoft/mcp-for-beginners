# Testes e depuração

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilize CPython **3.13.17**, **mcp 2.3.0**, e o Inspector opcional **2.18.0**.
O [diretório de testes](../../../../11-MCPServerHandsOnLabs/solution/tests) é código-fonte executável, não pseudocódigo.
Reserve 45–90 minutos, excluindo a configuração. Conclua
[o desenvolvimento de ferramentas](../06-Tools/README.md) e a
[configuração offline](../solution/README.md#run-without-external-services).
As verificações da base de dados ativa e do fornecedor requerem os serviços opcionais dos laboratórios 04
e 07; ainda pode concluir o percurso offline sem eles.

## Objetivos de aprendizagem

- Implementar conjuntos de testes unitários e de integração.
- Escolher limites adequados para testes de ferramentas/e da base de dados.
- Depurar falhas do protocolo, da aplicação, da base de dados e do fornecedor.
- Validar o desempenho sob carga realista.
- Monitorizar resultados com telemetria acionável.
- Automatizar verificações determinísticas em CI.

## Executar o conjunto offline

Em `solution`, depois de instalar `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Ficheiro de teste | Evidência | Não comprova |
| --- | --- | --- |
| `test_protocol.py` | Cliente oficial real/encaminhamento do servidor, todas as ferramentas, ordem determinística das listas, MRTR, validação, armazenamento recusado, erros de dependências | Execução das políticas da base de dados |
| `test_stdio.py` | Transporte de subprocesso JSON-RPC real, descoberta, `resultType`, erro de versão, erro de recurso em falta, MRTR, registo em stderr sem notificações de registo do protocolo | Autorização HTTP ou interoperabilidade com o anfitrião |
| `test_database.py` | Definições locais à transação, associação de parâmetros, reversão/contrato de lançamento | Aplicação de RLS pelo PostgreSQL |
| `test_embeddings.py` | Cliente HTTP real com transporte injetado, implementação/do corpo/contrato de audiência, erros do fornecedor | Um pedido ativo ao Foundry |
| `test_documents.py` | Instruções de destino atuais, Python/sintaxe SQL, estruturas JSON, excertos do código-fonte, ligações locais | Comportamento em tempo de execução da configuração/da nuvem |
| `test_live_database.py` | RLS com função restrita e reutilização do conjunto de ligações reais, quando configuradas | Alta disponibilidade ou escala de produção na nuvem |

Os objetos simulados de teste implementam as interfaces do repositório/e do fornecedor externos. A aplicação
não contém um modo simulado nem uma opção para contornar. O harness da ligação executa uma raiz de composição exclusiva dos testes com o mesmo registo de ferramentas e o SDK real.
Inspecionar o comportamento de várias interações

## A

prova manual de MRTR inspeciona o resultado intermédio `InputRequiredResult`, confirma
a forma do esquema do método/e tenta novamente com `ElicitResult`. Também testa uma resposta de armazenamento não autorizada e os resultados de recusa
e cancelamento. O teste JSON-RPC/observa o mesmo fluxo num canal stdio real.
O cliente de teste utiliza o modo atual e envia explicitamente

valida e adota a resposta, e verifica a versão de protocolo selecionada. `server/discover`,
Um teste de regressão executa o ponto de entrada do cliente de exemplo através do encaminhamento do SDK real
e exige um pedido de descoberta, apesar da cache de descoberta sintética do modo fixo.
Não inicializa uma sessão legada nem infere o suporte do protocolo apenas com base na versão do pacote.
é um resultado intermédio, não um relatório concluído com sucesso.
Verificar o PostgreSQL real em separado
`input_required` Disponibilize e preencha uma base de dados dedicada, conforme descrito no

## laboratório 04

. Defina
[o início de sessão de execução restrito](../04-Database/README.md)e, em seguida, execute: `TEST_DATABASE_URL` O teste nunca cria nem elimina uma base de dados. Não aceita credenciais de superutilizador ou
como evidência válida. Utiliza um conjunto de uma ligação para

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

exercitar a reutilização do contexto, verificar os totais conhecidos de Seattle
`BYPASSRLS` e Redmond, verificar a recusa sem contexto, forçar uma reversão e tentar uma escrita proibida.
Sem esse DSN, o pytest ignora a verificação ativa. O resto do conjunto não/comprova que o PostgreSQL aplicou RLS. Utilize uma base de dados descartável e preenchida, não
credenciais de produção.

Depurar por limite
Comece por
para o comportamento de negócio e, depois, por

## para o enquadramento da

serialização. Em caso de falhas em tempo real, verifique a conectividade à base de dados com o início de sessão restrito antes de iniciar um anfitrião MCP. Verifique a configuração do fornecedor `test_protocol.py` de forma independente, utilizando ferramentas aprovadas e registos sanitizados. `test_stdio.py` Utilize pontos de interrupção em
, na transação do repositório e no adaptador do fornecedor./Registe o nome da ferramenta, o resultado e a duração, não os valores de entrada nem os tokens de acesso.
Mantenha o stderr visível para o operador; nunca adicione chamadas de diagnóstico
ao stdout do servidor

stdio. `operation`O servidor regista eventos através do módulo
de Python no stderr. O registo do protocolo MCP
foi descontinuado em 2026-07-28, por isso o exemplo não chama o auxiliar de `print` notificação de registo do SDK. O teste de ligação verifica que um pedido que fornece
a

chave de metadados continua sem receber `logging` , que a linha de registo do operador aparece no stderr e
que o stdout permanece como JSON-RPC puro. Não chama o método persistente de nível de registo removido. Execute o conjunto com os avisos tratados como erros para comprovar que a aplicação não utiliza nenhum auxiliar do SDK descontinuado:
Conceber testes de carga significativos
A latência é o tempo que um pedido demora. A latência p95 é o valor abaixo do qual se situam 95% das latências de pedido observadas. Um trabalho de integração contínua `io.modelcontextprotocol/logLevel` CI
`notifications/message`executa automaticamente verificações quando há alterações.
Utilize dados sintéticos e identidades de carga separadas. Aumente a simultaneidade por etapas,
mantendo um corpus fixo de relevância de consultas. Meça a latência p50
p95

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## p99, a taxa de

tempo limite, a espera pelo conjunto de ligações, a utilização da CPU da base de dados
e (O, a limitação de pedidos pelo fornecedor e a)
correção entre armazenamentos. Inclua cancelamentos, respostas 429 do fornecedor

e 5xx, caches frias e uma consulta lenta
enquanto outro armazenamento está ativo./Indique o tamanho do conjunto de dados, os limites do conjunto de ligações, a configuração dos índices e o nível de serviço do/hardware e da/nuvem,
a combinação de pedidos e a duração observada. Um ciclo rápido de ferramentas simuladas é um/microteste de encaminhamento, não um resultado de débito de produção nem de isolamento entre inquilinos./Contrato de CI
A CI deve utilizar CPython 3.13.17, instalar/mcp 2.3.0 e executar
a partir de

. Interrompa o trabalho em caso de código de saída diferente de zero./As verificações predefinidas não necessitam de credenciais ativas. Restrinja as credenciais de integração a um trabalho protegido e opcional; não as exponha a código não fidedigno.
As compilações de contentores, a implementação na nuvem e a interação com a interface são verificações distintas,
não pressupostos associados a um teste unitário aprovado.

## Testar

Introduza um armazenamento incorreto num pedido exclusivo dos testes e uma resposta malformada do fornecedor no transporte simulado. Confirme que cada um falha no limite esperado. `solution/requirements-test.txt`Em seguida, remova as alterações e volte a executar. Anote que evidências seriam necessárias
`python -m pytest -q` para verificar cada dependência externa num ambiente real. `solution`Verifique se compreendeu: a aprovação de
demonstra o contrato da transação simulada, não a aplicação efetiva de RLS. É necessário o
teste da base de dados ativa configurada para verificar a própria política.

O que aprendeu
Os testes só comprovam propriedades nos limites que executam.

## Anterior: pesquisa semântica

Seguinte: integração com VS Code.
x
x
x

x `test_database.py` x
x
x

## x

x
[x](../07-Semantic-Search/README.md) |
[x](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->