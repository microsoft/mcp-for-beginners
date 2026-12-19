# Evidências de validação do Módulo 07

**Verificado:** 2026-12-03. **Escopo:** fonte em inglês e o novo Python local
de amostra usando `07-LessonsfromEarlyAdoption` apenas. Este registro não certifica
outros módulos, cópias traduzidas, servidores externos ou implantações em produção.

## Resultado

O servidor e o cliente Python substitutos são executados com o
`mcp==2.3.0` pacote oficial. **Nove testes de integração foram aprovados** após restaurar as
dependências diretas fixadas em um ambiente novo. Eles exercitam subprocessos
stdio reais e solicitações modernas brutas, não um SDK simulado.

Os três cenários de negócios são ilustrativos. Resultados de clientes e
garantias de conformidade afirmados anteriormente não tinham respaldo em evidências nos
artigos e foram removidos. Os resultados reais de clientes continuam **NÃO VERIFICADOS**.

## Evidências dos achados e das substituições

Os links para as fontes originais abaixo estão fixados na linha de base
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`, não em uma ramificação que muda continuamente.

| Achado | Evidência original | Resolução e evidência |
| --- | --- | --- |
| 07-01: Adotantes e resultados numéricos sem fontes | [Resultado de suporte](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) afirma redução de custos de 30% e melhoria de consistência de 45%; o [resultado financeiro](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) afirma implantações 40% mais rápidas. Nenhum estudo, atribuição a clientes, conjunto de dados ou método de medição acompanha esses números. | **NÃO VERIFICADO**, não são resultados medidos. [README.md](README.md) agora identifica os cenários inventados, preserva as lições de domínio e especifica como os resultados poderiam ser medidos. Nenhum número substituto de desempenho é afirmado. |
| 07-02: O trecho Python não é um exemplo executável do SDK oficial | [As importações e os manipuladores originais](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) usam `modelcontextprotocol.create_server`, `ServerConfig`, além de manipuladores de aplicação não definidos. No ambiente limpo do SDK oficial, `find_spec("modelcontextprotocol")` retornaram `None`; `mcp.server.mcpserver.MCPServer` importados com sucesso. | Substituídos por [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) e [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), com base no [exemplo oficial de registro](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), além de testes stdio reais. |
| 07-03: O trecho de saúde e a garantia de conformidade não têm base executável | [O trecho C# original](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) usa `MCPHostClient`, `EncryptionLevel.Medical`, e `HIPAACompliantAuthProvider` sem um pacote/ou implementação de projeto, e então afirma conformidade total com a HIPAA. | Substituído por uma ferramenta executada de referência sintética de saúde. A utilidade clínica e a conformidade continuam **NÃO VERIFICADAS**; nenhuma avaliação clínica ou jurídica foi realizada. Não se afirma que o trecho removido tenha sido compilado. |
| 07-04: O trecho financeiro não tem uma implementação executável | [O trecho Java](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) original `org.mcp`, `SOCCompliantAccessControl`faz referência a provedores específicos da aplicação sem código-fonte ou manifesto de compilação. | Substituído por aritmética decimal limitada via MCP. Os testes cobrem um resultado conhecido, probabilidades zero/e totais, recuperação, exposição máxima, arredondamento de meio centavo e entrada inválida. A compilação Java do trecho antigo é **NÃO VERIFICADA**; não havia um projeto Java completo neste módulo. |
| 07-05: Os exemplos reconstruídos de Playwright e Azure não são implementações executáveis dos publicadores | [O código original do navegador](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) usa `createServer` de `modelcontextprotocol`; [A seção Azure](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) apresenta hospedagem gerenciada e um recurso `mcp.microsoft.com/v1` personalizado sem implementação. | Substituído por links para fontes dos publicadores e limites concretos de experimentação. A [fonte do Playwright](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) identifica seu pacote real. A [fonte do Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) distingue ferramentas de serviço de hospedagem remota. Nenhuma das implementações externas foi executada. |
| 07-06: As instruções de configuração incluem pacotes incompatíveis e orientações desatualizadas sobre hosts | [O guia original do fornecedor](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) direciona a configuração do VS Code para `settings.json`; as linhas 278, 319 e 338 incluem nomes antigos de pacotes do MarkItDown, Playwright e Dev Box. | [O guia revisado](microsoft-mcp-servers.md) inclui links para as orientações atuais de host e evidências dos publicadores fixadas. As identidades corretas documentadas são Python `markitdown-mcp`, npm `@playwright/mcp`e as listadas no diretório `@microsoft/devbox-mcp`. A instalação continua **NÃO VERIFICADA**; comandos de um clique sem versões fixadas foram removidos, em vez de serem substituídos silenciosamente. |
| 07-07: O comando antigo do Foundry não é uma orientação atual para o serviço | [A configuração original do Foundry](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) instala a implementação experimental baseada em Git. | O [aviso do publicador](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) marca explicitamente essas informações como desatualizadas e direciona os leitores a uma prévia remota. O guia agora preserva essa distinção. A disponibilidade da prévia e o suporte ao protocolo continuam **NÃO VERIFICADOS**. |
| 07-08: As descrições de servidores externos exageram a compatibilidade e os resultados | [A visão geral original](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) afirma impacto no mundo real sem medições; a [anedota sobre o navegador](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) afirma que um teste gerado foi aprovado na primeira execução, sem um artefato executável. | Toda integração externa agora tem um limite explícito de **NÃO VERIFICADO** execução do/protocolo. Descrições de fontes não são resultados de descoberta, certificações de segurança nem evidências de produtividade medida. A atribuição indisponível a um blog sobre SQL e as anedotas sem respaldo foram removidas. |

Estes são achados sobre documentação e reprodutibilidade de amostras. Este registro
não divulga informações privadas sobre vulnerabilidades nem afirma constituir uma avaliação
exaustiva de segurança.

## Fontes e verificações de versões

A [URL da especificação mais recente](https://modelcontextprotocol.io/specification/latest)
redirecionou para `2026-07-28.md` durante esta revisão. O
[changelog versionado](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
define solicitações sem estado, descoberta, metadados de resultado, campos de cache e
alterações nos códigos de erro usados pelos testes.

A tag oficial do SDK Python `v2.3.0` foi resolvida por meio da API de referência Git do GitHub
para o commit `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
O pacote instalado informou a versão `2.3.0`. Os links para fontes de registro, prompts,
descoberta e adoção estão no [README da amostra](samples/python/README.md).
Os dados fictícios e a fórmula do domínio são código didático original.

As descrições das capacidades externas foram verificadas com estas fontes dos publicadores:

| Repositório do publicador | Revisão analisada | Fonte |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Diretório](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) e [README do Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [README do MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Aviso de descontinuação](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

As descrições de Dev Box, SQL e Microsoft 365 Agents Toolkit são atribuídas ao
diretório da Microsoft, não a uma análise de suas implementações.
Não se afirma que qualquer uma das dez integrações externas tenha sido executada.

## Reproduzir as verificações locais

No PowerShell, a partir da raiz do repositório:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

Na execução registrada, o ambiente virtual foi colocado no armazenamento de
artefatos da sessão, em vez de ser incluído no repositório. Os comandos usaram
o executável Python com caminho absoluto desse ambiente; a versão com caminho
relativo acima é o fluxo de trabalho equivalente para contribuidores.

| Verificação | Resultado observado |
| --- | --- |
| Ambiente de execução | Windows x64, CPython `3.13.17` |
| Restauração de dependências em ambiente novo | Código de saída 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Código de saída 0; `No broken requirements found.` |
| Compilação Python | Código de saída 0 |
| Pytest | Código de saída 0; `9 passed` |
| Cliente documentado | Código de saída 0; campos observados abaixo |
| Lint de Markdown | Código de saída 0; CLI `0.24.2`, mecanismo `0.42.2` |

Campos observados do cliente (trecho, não a saída completa):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

Os [testes de integração](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) comprovam:

- Descoberta real no servidor com o cache desabilitado, seguida de verificações
  tipadas de capacidades, ferramentas, recursos e prompts.
- Ambos os tópicos de suporte e os marcadores de revisão humana, o dado fixo
  de saúde `"12.00"` e o resultado de perda esperada.
- Cinco casos-limite financeiros, incluindo limite zero/de perda total, exposição máxima
  e comportamento de arredondamento para cima em meio centavo.
- Erros explícitos para recurso desconhecido/argumentos ausentes de dados fictícios e quatorze valores financeiros inválidos,
  incluindo valores não finitos, negativos, fora do intervalo,
  com precisão excessiva, tipo incorreto, notação científica e nova linha final.
- Erro JSON-RPC de recurso ausente `-32602`.
- O cliente documentado completo como processo separado.
- Descoberta e listagens stdio brutas **sem inicialização**, campos obrigatórios do resultado
  e do cache, metadados de identidade do servidor e versão não compatível `-32022`.

As solicitações brutas são independentes da serialização do cliente de alto nível.
Isto não é um teste exaustivo de conformidade com o protocolo.

## Verificação independente com a CLI do Inspector

Em 2026-12-03, a CLI oficial do Inspector informou a versão `2.17.0` e
listou e chamou com sucesso as ferramentas do novo servidor em **modo** moderno.
O checkout de código-fonte somente leitura foi verificado em
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
O Node.js informou `v26.14.0`. Isto constitui evidência para essa **CLI compilada a partir do código-fonte,**,
não para o pacote npm publicado, a interface do navegador ou uma auditoria da árvore do Inspector.

As duas invocações terminaram com código zero. `tools/list` retornou três ferramentas:
`lookup_support_article`, `get_training_case`, e `estimate_demo_expected_loss`.
A chamada `estimate_demo_expected_loss` retornou `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, e `formula_version="demo-el-v1"`.

Os comandos abaixo usam o mesmo ambiente Python acima. Defina `$node` como o
executável do Node, `$inspector` como o
`clients\cli\build\index.js`da compilação do código-fonte, e `$artifacts` como um diretório temporário privado existente
contendo `inspector-client.json` com `{}`. A configuração e o estado permanecem
nesse diretório temporário, não na configuração do Inspector de outro usuário.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` preserva entradas decimais como strings em vez de depender da coerção de
chaves/e valores. Cada comando inicia seu próprio processo de servidor stdio.
A execução registrada salvou os arquivos JSON completos dos resultados e os
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, e
`module07-inspector-loss.stderr.log` no armazenamento de artefatos da sessão. Os
resultados analisados foram verificados quanto à presença exata de três ferramentas e de um resultado
bem-sucedido e sintético de perda esperada de `"12.00"`.

Isto acrescenta evidências entre clientes apenas para o servidor local. Não verifica
integrações externas, HTTP, fluxos de trabalho da interface nem conformidade total com o protocolo.

## Limitações e validação contínua

**NÃO VERIFICADOS:** transporte e cabeçalhos HTTP, autorização OAuth/remota, implantação na nuvem,
fluxos de trabalho do navegador, integrações com EHR,/bancos de dados, chamadas a provedores,
eficácia clínica, validade do modelo de risco, conformidade, revisões de
servidores externos, execução fora do Windows e versões de ambiente de execução diferentes do CPython
`3.13.17`. Nenhum desses itens foi exigido ou exercitado nos testes locais com dados fictícios.

As dependências têm versões diretas fixadas, mas não um arquivo de bloqueio transitivo completo.
A disponibilidade futura dos pacotes e futuras restaurações em ambientes novos exigem novas evidências.
A aprovação nessas verificações não comprova atualidade ou segurança futuras.

O contrato de validação consiste em `requirements-test.txt`, no comando pytest
acima e no comando documentado do cliente. Ele foi fornecido ao
responsável pela CI raiz coordenadora; esta alteração exclusiva do módulo não edita fluxos de trabalho da raiz
nem afirma que esses fluxos tenham sido executados.

Alterações em inglês que exigem retradução automatizada normal:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, e
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
Nenhum arquivo em `translations/` ou `translated_images/` foi alterado.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->