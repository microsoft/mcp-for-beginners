# Observe um endpoint alojado sem presumir a sua revisão

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

O laboratório de migração local comprova o comportamento de julho do curso. Um serviço alojado é
uma observação separada, não uma garantia. Estas capturas datadas mostram o
[endpoint MCP do Microsoft Learn](https://github.com/MicrosoftDocs/mcp) a responder através de
um cliente SDK. Não foi chamada nenhuma ferramenta, não foram fornecidas credenciais e não foi utilizado nenhum recurso pago
.

## Observado em 5 de dezembro de 2026

Cliente: Python 3.13.14, `mcp==2.3.0`, Windows. Endpoint:
`https://learn.microsoft.com/api/mcp`.

| Início UTC | Modo e evidências | Resultado | O que comprova |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Modo moderno obrigatório](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), um `server/discover` pedido com a revisão de julho `_meta` | HTTP 200 com JSON-RPC `-32601`: `Method 'server/discover' is not available.` O cliente termina com o código 1 e não envia nenhum `initialize`. | Esta sonda não comprovou o suporte de julho. O sucesso HTTP, por si só, não é sucesso RPC. O erro, por si só, não identifica uma revisão mais antiga. |
| 01:47:56.823829 | [Legado explícito](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), uma ligação separada com `initialize`, `notifications/initialized`, e `tools/list` | O handshake pediu 2025-11-25 e o servidor selecionou **2025-06-18**. A única página do catálogo listava `microsoft_docs_search`, `microsoft_code_sample_search`, e `microsoft_docs_fetch`, sem cursor seguinte. | A ligação capturada usou 2025-06-18. A listagem de ferramentas não comprova a sua execução, o comportamento de julho, a entrega de subscrições ou o suporte de extensões. |

A falha moderna é um caso não suportado esperado nesta observação datada,
não uma autorização para reverter silenciosamente para uma versão anterior. O segundo comando abaixo é uma escolha de compatibilidade separada e explícita. Um HTTP 401 ou 403 é uma falha de autorização,
não uma prova de um protocolo mais antigo; o observador gera uma exceção em vez de registar uma
observação legada bem-sucedida.
São frames JSON-RPC descodificados e observações do estado HTTP, não uma captura de

pacotes.
são notas do gravador. O SDK legado também tentou executar as tarefas de manutenção do transporte; dois registos de estado HTTP 405 não têm método RPC e `event` não identificam uma revisão de protocolo. Nenhum dos registos contém credenciais HTTP, cookies ou identificadores de sessão.
As instruções do servidor e as descrições das ferramentas na captura são dados não fidedignos,
não instruções para o leitor nem autorização para chamar ferramentas.
Reproduzir deliberadamente
O laboratório normal e a CI permanecem offline. Depois de executar a
configuração de Python

## , execute a partir de

Para a observação acima, espere o código de saída
[e o erro de descoberta. Não tente novamente automaticamente no modo legado. Para fazer uma](../solution/python/README.md#prerequisites-and-setup)observação legada independente deliberadamente:
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

Espere o código de saída **1**, `Wire evidence: unproven`,
e
para a versão do serviço capturada.

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

As respostas futuras podem ser diferentes. Ambos os comandos têm um limite total de 45 segundos e guardam marcas temporais UTC, versões do cliente e frames. O observador **0** tem um endpoint público fixo, nenhuma opção de credenciais e nenhum
`Wire evidence: legacy (initialize negotiated 2025-06-18)` caminho.
Sem
, falha antes de estabelecer ligação ou escrever uma observação.
Mantenha um novo ficheiro datado ao voltar a verificar; não substitua as capturas históricas `tools/call` para fazer um teste passar. Classifique um resultado alterado com base nas evidências transmitidas pela rede.
Verificar offline `--live`usa pares loopback para verificar a recusa, a listagem legada explícita,

as falhas de autorização e a ativação explícita em direto. Também lê as
capturas submetidas e comprova que

## nenhuma das duas

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` satisfaz
. Estas verificações são executadas
na CI de exemplo sem fazer qualquer pedido ao Microsoft Learn. Protegem a interpretação **das evidências datadas, não a disponibilidade contínua do serviço em direto.** Limitações `require_modern`Os dois exemplos alojados do Foundry Toolbox continuam
NÃO VERIFICADOS
não foi utilizado nenhum projeto,

## endpoint nem credencial real. Consulte a

- lição 3.16 **e a**: lição avançada do Foundry
  Este é o cliente Python a comunicar com um único servidor remoto público, não um Inspector, [VS Code, navegador, tenant autenticado ou certificação entre hosts.](../../16-foundry-toolbox/README.md)
  A publicidade [não é prova de que uma notificação tenha sido entregue.](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- Tasks, Apps, autorização e execução de ferramentas não foram testadas remotamente.
  A
- observação de 3 de dezembro `listChanged` mantém-se como registo histórico; estas capturas acrescentam evidências reproduzíveis sem
  alterar o alvo de julho do curso.
- observar a disponibilidade continuada do serviço em direto. [limites](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  Os exemplos alojados do Foundry Toolbox permanecem
  NÃO VERIFICADOS

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->