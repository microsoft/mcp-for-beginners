# Testes e depuração

Esta lição tem como alvo a especificação [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use o CPython **3.13.17**, **mcp 2.3.0**, e o Inspector opcional **2.18.0**.
O [diretório de testes](../../../../11-MCPServerHandsOnLabs/solution/tests) é código-fonte executável, não pseudocódigo.
Reserve de 45 a 90 minutos, sem contar a configuração. Conclua
[o desenvolvimento de ferramentas](../06-Tools/README.md) e a
[configuração offline](../solution/README.md#run-without-external-services).
As verificações do banco de dados e do provedor ao vivo exigem os serviços opcionais dos laboratórios 04
e 07; ainda é possível concluir o percurso offline sem eles.

## Objetivos de aprendizagem

- Implementar conjuntos de testes unitários e de integração.
- Escolher limites apropriados para testes de ferramentas/e do banco de dados.
- Depurar falhas de protocolo, aplicação, banco de dados e provedor.
- Validar o desempenho sob carga realista.
- Monitorar os resultados com telemetria acionável.
- Automatizar verificações determinísticas na CI.

## Executar o conjunto offline

Em `solution`, após instalar `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Arquivo de teste | Evidência | Não comprova |
| --- | --- | --- |
| `test_protocol.py` | Roteamento do servidor pelo cliente oficial real, todas as ferramentas, ordem determinística da lista, MRTR, validação, lojas negadas, erros de dependência/Roteamento do servidor, todas as ferramentas, ordem determinística da lista, MRTR, validação, lojas negadas, erros de dependência | Execução da política do banco de dados |
| `test_stdio.py` | Transporte real de subprocesso JSON-RPC, descoberta, `resultType`, erro de versão, erro de recurso ausente, MRTR, registro em stderr sem notificações de log do protocolo | Autorização HTTP ou interoperabilidade com o host |
| `test_database.py` | Configurações locais à transação, vinculação de parâmetros, rollback/contrato de lançamento | Aplicação de RLS pelo PostgreSQL |
| `test_embeddings.py` | Cliente HTTP real com transporte injetado, implantação/corpo/contrato de público-alvo, erros do provedor | Uma solicitação real ao Foundry |
| `test_documents.py` | Instruções de destino atuais, sintaxe/SQL, formatos JSON, trechos de código-fonte, links locais | Nuvem/comportamento em tempo de execução da configuração |
| `test_live_database.py` | RLS com função restrita real e reutilização do pool quando configurado | Alta disponibilidade ou escala de produção na nuvem |

Os dublês de teste implementam as interfaces do repositório/externo do provedor. O app
não contém modo de simulação nem sinalizador de bypass. O harness de comunicação executa uma raiz de composição exclusiva para testes, com o mesmo registro de ferramentas e o SDK real.
composição exclusiva para testes, com o mesmo registro de ferramentas e o SDK real.

## Inspecionar o comportamento de várias viagens de ida e volta

O teste manual de MRTR inspeciona o resultado intermediário `InputRequiredResult`, confirma
o formato do esquema do método/e tenta novamente com `ElicitResult`. Ele também testa uma resposta de loja
não autorizada e os resultados de recusa/e cancelamento. O teste JSON-RPC
observa o mesmo fluxo em um pipe stdio real.

O cliente de teste usa o modo atual e envia explicitamente `server/discover`,
valida e adota a resposta, além de verificar a versão de protocolo selecionada.
Um teste de regressão executa o ponto de entrada do cliente de exemplo pelo roteamento real do SDK
e exige uma solicitação de descoberta, apesar do cache sintético de descoberta do modo fixo.
Ele não inicializa uma sessão legada nem deduz o suporte ao protocolo apenas com base na versão
de um pacote.
`input_required` é um resultado intermediário, não um relatório concluído com sucesso.

## Verificar o PostgreSQL real separadamente

Provisione e preencha um banco de dados dedicado conforme descrito no
[laboratório 04](../04-Database/README.md). Defina `TEST_DATABASE_URL` como o login de tempo de execução
restrito e execute:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

O teste nunca cria nem exclui um banco de dados. Ele não aceita credenciais de superusuário nem
`BYPASSRLS` como evidência válida. Usa um pool de uma conexão para
exercitar a reutilização do contexto, verificar os totais conhecidos de Seattle/e Redmond, testar a negação sem contexto
forçar rollback e tentar uma gravação proibida.

Sem esse DSN, o pytest ignora a verificação ao vivo. O restante do conjunto não
comprova que o PostgreSQL aplicou RLS. Use um banco de dados descartável e preenchido, não
credenciais de produção.

## Depurar por limite

Comece com `test_protocol.py` para o comportamento de negócio e, em seguida, use `test_stdio.py` para o
enquadramento/da serialização. Em caso de falhas ao vivo, verifique a conectividade com o banco de dados usando o login
restrito antes de iniciar um host MCP. Verifique a configuração do provedor
separadamente, usando ferramentas aprovadas e logs sanitizados.

Use pontos de interrupção em `operation`, na transação do repositório e no
adaptador do provedor. Registre o nome da ferramenta, o resultado e a duração, não os valores de entrada nem os tokens de acesso.
Mantenha o stderr visível para o operador; nunca adicione chamadas de diagnóstico `print` à saída stdout do servidor
stdio.

O servidor registra mensagens usando o módulo `logging` do Python, em stderr. O registro do protocolo MCP
está obsoleto em 2026-07-28, então o exemplo não chama o auxiliar de
notificação de log do SDK. O teste de comunicação verifica que uma solicitação que fornece
a chave de metadados `io.modelcontextprotocol/logLevel` ainda não recebe
`notifications/message`, que a linha de log do operador aparece em stderr e
que stdout permanece como JSON-RPC puro. Ele não chama o método persistente de nível de log
removido. Execute o conjunto com avisos tratados como erros para comprovar que o app não usa
nenhum auxiliar obsoleto do SDK:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Projetar testes de carga significativos

Latência é o tempo que uma solicitação leva. A latência p95 é o valor abaixo
do qual ficam 95% das latências de solicitação observadas. Uma tarefa de integração contínua (CI)
executa verificações automaticamente quando há alterações.

Use dados sintéticos e identidades de carga separadas. Aumente a simultaneidade em etapas,
mantendo fixo o corpus de relevância das consultas. Meça a latência/p50,/p95,/p99, a taxa de
timeouts, a espera no pool, o uso de CPU do banco de dados,/E/S,/a limitação de taxa do provedor e a correção entre lojas.
Inclua cancelamento, respostas 429 e/5xx do provedor, caches frios e uma consulta lenta
enquanto outra loja estiver ativa.

Informe o tamanho do conjunto de dados, os limites do pool, a configuração dos índices, o hardware/e o nível de serviço,
a combinação de solicitações e a duração observada. Um loop rápido de ferramenta simulada é um microbenchmark de roteamento,
não um resultado de taxa de transferência em produção nem de isolamento entre locatários.

## Contrato de CI

A CI deve usar CPython 3.13.17, instalar `solution/requirements-test.txt`e executar
`python -m pytest -q` a partir de `solution`. Faça o job falhar se o código de saída for diferente de zero.
As verificações padrão não precisam de credenciais ativas. Restrinja as credenciais de integração
a um job protegido e opcional; não as exponha a código não confiável.

Compilações de contêiner, implantação na nuvem e interação com a interface são verificações separadas,
não pressupostos associados a um teste unitário aprovado.

## Exercite

Introduza uma loja incorreta em uma solicitação exclusiva para testes e uma resposta malformada do provedor
no transporte simulado. Confirme que cada uma falha no limite esperado.
Em seguida, remova as alterações e execute novamente. Anote quais evidências seriam necessárias
para verificar cada dependência externa em um ambiente real.

Verifique sua compreensão: passar em `test_database.py` comprova o contrato de transação
simulado, não a aplicação real de RLS. É necessário o teste com o banco de dados
ativo configurado para verificar a própria política.

## O que você aprendeu

Os testes comprovam propriedades apenas nos limites que exercitam.
[Anterior: pesquisa semântica](../07-Semantic-Search/README.md) |
[Próximo: integração com VS Code](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->