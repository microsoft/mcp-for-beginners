# Descobrir não é o mesmo que confiar em Python

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Valide uma listagem local do registo, fixe as definições das ferramentas aprovadas por uma pessoa,
e mantenha o resultado das ferramentas como dados citados. Leia a [descrição geral do laboratório](../../README.md)
primeiro.

## Pré-requisitos e configuração

Utilize Python 3.13.17. Neste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

No macOS/Linux, ative com `source .venv/bin/activate` em vez disso. O único
elemento fixado é o MCP SDK 2.3.0. A verificação do esquema utiliza `jsonschema`, que o SDK
já instala.

## Executar

```powershell
python -W error client.py
```

O cliente valida as três listagens em `fixtures`, inicia `server.py` através de
stdio três vezes e imprime um relatório JSON. Compare-o com o
[resultado esperado](../../README.md#run-the-lab).

A parte opcional é Beta. Cada execução inicia a fixture numa porta livre
`127.0.0.1` e depois termina-a:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Ficheiros

| Ficheiro | Finalidade |
| --- | --- |
| `trust_gate.py` | Validação da listagem, reconciliação do pacote, lista de permissões indexada pela origem, cálculo do hash das definições, controlo das ferramentas e resultado citado |
| `server.py` | A `MCPServer` fixture. Execute-a com `--variant trusted` ou `--variant changed` através de stdio. Para a parte opcional, `loopback_http` disponibiliza-a em `127.0.0.1` com um AI Catalog e um Server Card. |
| `client.py` | Tutorial das três execuções |
| `server_card.py` | Obtenção e validação do cartão da parte opcional Beta, e comparação com `server/discover` |
| `server_card_elective.py` | Executa a parte opcional para uma variante do cartão |
| `skill_gate.py` | O controlo do lado do anfitrião da parte opcional Skills: verificações do manifesto, aprovações vinculadas à origem, leituras verificadas sob pedido e `allowed-tools` concessões |
| `fixtures/skills.json` | Três `skills/list` instantâneos registados: fidedigno, um ficheiro adicionado e uma descrição alterada |
| `test_discover_vs_trust.py` | Os 37 testes offline |
| `fixtures/` | Uma listagem válida, uma inválida, uma com espaço de nomes incorreto e metadados de pacote locais com o seu `mcp-name` marcador |
| `schema/` | Os esquemas fixados do registo e do Server Card, as respetivas licenças e [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) com URLs, commits e hashes SHA-256 |

## Verificação

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Espera-se que os 37 testes passem. Também os pode executar com
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

Os testes não utilizam a rede para além de `127.0.0.1` e não utilizam credenciais, e a fixture
nunca escreve em lado nenhum. A maioria liga-se a um servidor no mesmo processo. Os testes da parte opcional
iniciam a fixture HTTP numa porta loopback livre, e os testes do script documentado
executam `client.py` e `server_card_elective.py` como subprocessos, com
avisos tratados como erros.

| Classe de teste | O que comprova |
| --- | --- |
| `ListingTests` | A listagem válida é aceite. A listagem inválida não passa a validação do esquema fixado, e a listagem com espaço de nomes incorreto falha na validação do espaço de nomes e da propriedade. Espaços de nomes semelhantes, incompatibilidades de pacotes, marcadores npm ou OCI incorretos, intervalos de versões e alterações nos bytes do esquema são recusados. |
| `DiscoveryIsNotPermissionTests` | Uma ferramenta descoberta não pode ser chamada até estar na lista de permissões. `readOnlyHint` não concede aprovação. A aprovação segue a origem configurada, não `serverInfo`. |
| `ToolPoisoningTests` | Uma definição inalterada é aceite. Uma descrição alterada, uma ferramenta nova ou uma alteração apenas às anotações é bloqueada até ser aprovada por uma pessoa. Os resultados alterados e o texto injetado permanecem dados citados com a respetiva origem. |
| `ServerCardElectiveTests` | Parte opcional Beta: um cartão correto corresponde a `server/discover` e não concede nada; um cartão divergente é preterido em favor de `server/discover`um cartão inválido não passa a validação do esquema, HTTP simples fora do loopback é recusado e uma entrada do catálogo precisa de exatamente um de `url` ou `data`. |
| `DocumentedScriptsTests` | Ambos os scripts são executados com `-W error`, não escrevem nada em stderr e apresentam os resultados principais. |

Voltar à [descrição geral do laboratório](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->