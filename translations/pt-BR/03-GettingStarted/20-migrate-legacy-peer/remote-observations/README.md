# Observe um endpoint hospedado sem presumir sua revisão

Esta lição tem como alvo [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

O laboratório local de migração comprova o comportamento de julho do curso. Um serviço hospedado é
uma observação separada, não uma garantia. Estas capturas datadas mostram o endpoint público
[endpoint MCP do Microsoft Learn](https://github.com/MicrosoftDocs/mcp) respondendo a
um cliente SDK. Nenhuma ferramenta foi chamada, nenhuma credencial foi fornecida e nenhum recurso pago
foi usado.

## Observado em 5 de dezembro de 2026

Cliente: Python 3.13.14, `mcp==2.3.0`, Windows. Endpoint:
`https://learn.microsoft.com/api/mcp`.

| Início UTC | Modo e evidência | Resultado | O que isso comprova |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Obrigatório moderno](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), uma `server/discover` solicitação com julho `_meta` | HTTP 200 contendo JSON-RPC `-32601`: `Method 'server/discover' is not available.` O cliente termina com código 1 e não envia nenhuma `initialize`. | Esta sondagem não comprovou o suporte a julho. O sucesso HTTP, por si só, não significa sucesso de RPC. O erro, por si só, não identifica uma revisão mais antiga. |
| 01:47:56.823829 | [Legado explícito](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), uma conexão separada com `initialize`, `notifications/initialized`, e `tools/list` | O handshake solicitou 2025-11-25 e o servidor selecionou **2025-06-18**. A única página do catálogo listou `microsoft_docs_search`, `microsoft_code_sample_search`, e `microsoft_docs_fetch`, sem cursor seguinte. | A conexão capturada usou 2025-06-18. Listar ferramentas não comprova sua execução, o comportamento de julho, a entrega de notificações nem o suporte a extensões. |

A falha moderna é um caso não suportado esperado para esta observação datada,
não uma permissão para fazer downgrade silenciosamente. O segundo comando abaixo é uma escolha de compatibilidade separada e
explícita. Um HTTP 401 ou 403 é uma falha de autorização,
não uma evidência de um protocolo mais antigo; o observador gera um erro em vez de registrar uma
observação legada bem-sucedida.

Estas são observações de quadros JSON-RPC decodificados e do status HTTP, não uma captura de
pacotes. `event` são notas do gravador. O SDK legado também tentou realizar a manutenção do
transporte; dois registros de status HTTP 405 não têm método RPC e
não identificam uma revisão do protocolo. Nenhum dos rastreamentos registra credenciais HTTP,
cookies ou identificadores de sessão.
As instruções do servidor e as descrições das ferramentas na captura são dados não confiáveis,
não instruções ao leitor nem permissão para chamar ferramentas.

## Reproduza deliberadamente

O laboratório normal e o CI permanecem offline. Após a
[configuração do Python](../solution/python/README.md#prerequisites-and-setup), execute a partir de
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

Para a observação acima, espere o código de saída **1**, `Wire evidence: unproven`,
e o erro de descoberta. Não tente novamente automaticamente no modo legado. Para fazer uma
observação legada independente de propósito:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Espere o código de saída **0** e
`Wire evidence: legacy (initialize negotiated 2025-06-18)` para a versão do serviço capturada.
Respostas futuras podem ser diferentes. Ambos os comandos têm um limite total de 45 segundos
e salvam registros de data e hora UTC, versões do cliente e quadros. O observador
tem um endpoint público fixo, nenhuma opção de credencial e nenhum `tools/call` caminho.
Sem `--live`isso, ele falha antes de se conectar ou gravar uma observação.

Mantenha um novo arquivo datado ao verificar novamente; não sobrescreva as capturas históricas
para fazer um teste passar. Classifique um resultado alterado com base nas evidências transmitidas.

## Verifique offline

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` usa pares de loopback para verificar a recusa, a listagem legada explícita,
as falhas de autorização e a opção de ativação ao vivo. Ele também lê as
capturas incluídas no repositório e comprova que **nenhuma das duas** satisfaz `require_modern`. Essas verificações são executadas
no CI de exemplo sem fazer solicitações ao Microsoft Learn. Elas protegem a interpretação
das evidências datadas, não a disponibilidade contínua do serviço ao vivo.

## Limites

- Os dois exemplos hospedados do Foundry Toolbox continuam **NÃO VERIFICADOS**: nenhum projeto
  endpoint ou credencial real foi usado. Consulte a [lição 3.16](../../16-foundry-toolbox/README.md)
  e a [lição avançada do Foundry](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- Este é o cliente Python se comunicando com um único servidor remoto público, não uma certificação do Inspector,
  do VS Code, de navegador, de locatário autenticado ou entre hosts.
- Anunciar `listChanged` não comprova que uma notificação foi entregue.
  Tarefas, Apps, autorização e execução de ferramentas não foram testadas remotamente.
- A [observação de 3 de dezembro](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  é mantida como histórico; estas capturas acrescentam evidências reproduzíveis sem
  alterar o alvo de julho do curso.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->