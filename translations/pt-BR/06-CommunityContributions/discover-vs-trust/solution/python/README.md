# Descobrir não é o mesmo que confiar em Python

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Valide uma listagem de registro local, fixe as definições das ferramentas aprovadas por uma pessoa
e mantenha a saída das ferramentas como dados citados. Leia primeiro a [visão geral do laboratório](../../README.md)
.

## Pré-requisitos e configuração

Use Python 3.13.17. Neste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

No macOS//Linux, ative com `source .venv/bin/activate` em vez disso. A única
fixação é MCP SDK 2.3.0. A verificação do esquema usa `jsonschema`, que o SDK
já instala.

## Execute

```powershell
python -W error client.py
```

O cliente valida as três listagens em `fixtures`, inicia `server.py` sobre
stdio três vezes e imprime um relatório JSON. Compare-o com a
[saída esperada](../../README.md#run-the-lab).

A atividade eletiva é Beta e opcional. Cada execução inicia o fixture em uma
`127.0.0.1` porta livre e depois o encerra:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Arquivos

| Arquivo | Finalidade |
| --- | --- |
| `trust_gate.py` | Validação da listagem, reconciliação do pacote, lista de permissões vinculada à origem, hash das definições, controle de acesso às ferramentas e saída citada |
| `server.py` | O `MCPServer` fixture. Execute-o com `--variant trusted` ou `--variant changed` via stdio. Para a atividade eletiva, `loopback_http` o disponibiliza em `127.0.0.1` com um AI Catalog e um Server Card. |
| `client.py` | O passo a passo das três execuções |
| `server_card.py` | A recuperação e validação do card da atividade eletiva Beta e a comparação com `server/discover` |
| `server_card_elective.py` | Executa a atividade eletiva para uma variante de card |
| `skill_gate.py` | O controle no lado do host da atividade eletiva Skills: verificações do manifesto, aprovações vinculadas à origem, leituras verificadas sob demanda e `allowed-tools` concessões |
| `fixtures/skills.json` | Três snapshots `skills/list` registrados: confiável, um arquivo adicionado e uma descrição alterada |
| `test_discover_vs_trust.py` | Os 37 testes offline |
| `fixtures/` | Uma listagem válida, uma inválida, outra com namespace incorreto e metadados de pacote locais com seu `mcp-name` marcador |
| `schema/` | Os esquemas fixados do registro e do Server Card, suas licenças e [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) com URLs, commits e hashes SHA-256 |

## Verificação

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Espere 37 testes aprovados. Você também pode executá-los com
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

Os testes não usam rede além de `127.0.0.1` e nenhuma credencial; o fixture
nunca grava em lugar algum. A maioria se conecta a um servidor em processo. Os testes da atividade eletiva
iniciam o fixture HTTP em uma porta loopback livre, e os testes do script documentado
executam `client.py` e `server_card_elective.py` como subprocessos com
avisos tratados como erros.

| Classe de teste | O que comprova |
| --- | --- |
| `ListingTests` | A listagem válida é aprovada. A listagem inválida não passa no esquema fixado, e a listagem com namespace incorreto falha na verificação de namespace e propriedade. Namespaces semelhantes, incompatibilidades de pacote, marcadores npm ou OCI incorretos, intervalos de versões e bytes de esquema alterados são recusados. |
| `DiscoveryIsNotPermissionTests` | Uma ferramenta descoberta não pode ser chamada até estar na lista de permissões. `readOnlyHint` não concede aprovação. A aprovação segue a origem configurada, não `serverInfo`. |
| `ToolPoisoningTests` | Uma definição inalterada é aprovada. Uma descrição alterada, uma nova ferramenta ou uma alteração apenas na anotação é bloqueada até que uma pessoa a aprove. Saída alterada e texto injetado permanecem dados citados com sua origem. |
| `ServerCardElectiveTests` | Atividade eletiva Beta: um card preciso corresponde a `server/discover` e não concede nada; um card divergente perde para `server/discover`, um card inválido não passa no esquema, HTTP simples fora do loopback é recusado, e uma entrada do catálogo precisa ter exatamente um de `url` ou `data`. |
| `DocumentedScriptsTests` | Ambos os scripts são executados com `-W error`, não escrevem nada em stderr e imprimem os resultados principais. |

Volte à [visão geral do laboratório](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->